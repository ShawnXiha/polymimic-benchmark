from __future__ import annotations

"""Constraint-aware reranking and family-aware synthetic generators."""

from dataclasses import dataclass
import random

import pandas as pd

from .common import (
    CandidateResult,
    row_components,
    row_float,
    row_int,
    row_string,
    row_string_list,
)
from ..data.constraints import (
    infer_branch_count,
    infer_composition,
    infer_family,
    tokenize_canonical_glycan,
)


def _motif_overlap_score(query_motifs: list[str], candidate_motifs: list[str]) -> float:
    """Measure how much of the query motif set is recovered."""

    if not query_motifs:
        return 0.0
    query_set = set(query_motifs)
    candidate_set = set(candidate_motifs)
    return len(query_set & candidate_set) / len(query_set)


def _component_overlap_score(
    query_components: dict[str, int], candidate_components: dict[str, int]
) -> float:
    """Return a count-aware Jaccard overlap over component dictionaries."""

    keys = set(query_components) | set(candidate_components)
    if not keys:
        return 1.0
    numerator = 0.0
    denominator = 0.0
    for key in keys:
        q_value = float(query_components.get(key, 0))
        c_value = float(candidate_components.get(key, 0))
        numerator += min(q_value, c_value)
        denominator += max(q_value, c_value)
    return numerator / denominator if denominator else 1.0


def _family_score(query_family: str, candidate_family: str) -> float:
    return 1.0 if query_family == candidate_family else 0.0


def _branch_score(query_branch: int, candidate_branch: int) -> float:
    return 1.0 / (1.0 + abs(query_branch - candidate_branch))


@dataclass(frozen=True, slots=True)
class RerankerWeights:
    """Weights for combining retrieval and structural-control signals."""

    component_overlap: float = 2.0
    family_match: float = 1.5
    branch_similarity: float = 1.0
    motif_overlap: float = 1.0
    retrieval_score: float = 0.25


@dataclass(frozen=True, slots=True)
class FamilyRepresentationConfig:
    """Configuration for the family-representation generator variants."""

    method_name: str = "family_representation"
    use_family_conditioning: bool = True
    use_branch_conditioning: bool = True
    mass_strategy: str = "family_mean"


class ConstraintAwareReranker:
    """Re-score retrieval candidates using explicit structural constraints."""

    def __init__(
        self, train_records: pd.DataFrame, weights: RerankerWeights | None = None
    ) -> None:
        self.train_records = train_records.reset_index(drop=True)
        self.weights = weights or RerankerWeights()
        self.by_id = {
            str(row["record_id"]): row for _, row in self.train_records.iterrows()
        }

    def rerank(
        self,
        query: pd.Series,
        candidates: list[CandidateResult],
        use_branch: bool = True,
        use_motif: bool = True,
    ) -> CandidateResult:
        """Select the highest-scoring candidate under the configured weights."""

        best_candidate: CandidateResult | None = None
        best_score = float("-inf")
        for candidate in candidates:
            row = self.by_id.get(candidate.candidate_id)
            if row is None:
                continue
            total_score = 0.0
            total_score += self.weights.component_overlap * _component_overlap_score(
                row_components(query), row_components(row)
            )
            total_score += self.weights.family_match * _family_score(
                row_string(query, "family"), row_string(row, "family")
            )
            if use_branch:
                total_score += self.weights.branch_similarity * _branch_score(
                    row_int(query, "branch_count"), row_int(row, "branch_count")
                )
            if use_motif:
                total_score += self.weights.motif_overlap * _motif_overlap_score(
                    row_string_list(query, "motifs"), row_string_list(row, "motifs")
                )
            total_score += self.weights.retrieval_score * float(candidate.score)
            if total_score > best_score:
                best_score = total_score
                best_candidate = CandidateResult(
                    method="constraint_aware",
                    query_id=row_string(query, "record_id"),
                    candidate_id=row_string(row, "record_id"),
                    candidate_glycan=row_string(row, "canonical_glycan"),
                    score=total_score,
                )
        if best_candidate is None:
            raise ValueError("No candidates available for reranking")
        return best_candidate


class FamilyAwarePrototypeGenerator:
    """Rewrite a family-matched training template into a synthetic candidate."""

    def __init__(self, train_records: pd.DataFrame, seed: int = 7) -> None:
        self.train_records = train_records.reset_index(drop=True)
        self.random = random.Random(seed)
        self.records_by_family = self._build_records_by_family()

    def _build_records_by_family(self) -> dict[str, list[dict[str, object]]]:
        grouped: dict[str, list[dict[str, object]]] = {}
        for _, row in self.train_records.iterrows():
            family = row_string(row, "family")
            typed_row = {str(key): value for key, value in row.to_dict().items()}
            grouped.setdefault(family, []).append(typed_row)
        return grouped

    def _parse_family_components(self, family: str) -> list[str]:
        return [token for token in family.split("+") if token]

    def _choose_template_family(
        self, target_family: str
    ) -> tuple[str, list[dict[str, object]]]:
        """Pick the nearest available family if the exact target is missing."""

        if target_family in self.records_by_family:
            return target_family, self.records_by_family[target_family]

        target_components = set(self._parse_family_components(target_family))
        best_family = ""
        best_records: list[dict[str, object]] = []
        best_overlap = -1.0
        for family, records in self.records_by_family.items():
            family_components = set(self._parse_family_components(family))
            union = target_components | family_components
            overlap = (
                float(len(target_components & family_components)) / float(len(union))
                if union
                else 0.0
            )
            if overlap > best_overlap:
                best_overlap = overlap
                best_family = family
                best_records = records
        return best_family, best_records

    def _target_components(self, query: pd.Series) -> dict[str, int]:
        components = row_components(query)
        if components:
            return components
        target_family = row_string(query, "family")
        family_tokens = self._parse_family_components(target_family)
        return {token: 1 for token in family_tokens}

    def _rewrite_glycan(self, template_glycan: str, target_family: str) -> str:
        """Swap leading tokens in a template toward the target family tokens."""

        tokens = tokenize_canonical_glycan(template_glycan)
        target_tokens = self._parse_family_components(target_family)
        if not target_tokens:
            return template_glycan
        rewritten = template_glycan
        limit = min(len(tokens), len(target_tokens))
        for index in range(limit):
            source = tokens[index]
            target = target_tokens[index]
            if source != target:
                rewritten = rewritten.replace(source, target, 1)
        return rewritten

    def generate_one(self, query: pd.Series) -> CandidateResult:
        """Generate one synthetic family-aware prototype for a query row."""

        target_family = row_string(query, "family")
        template_family, templates = self._choose_template_family(target_family)
        if not templates:
            raise ValueError("No templates available for family-aware generation")
        template = self.random.choice(templates)
        rewritten_glycan = self._rewrite_glycan(
            row_string(template, "canonical_glycan"),
            target_family,
        )
        rewritten_tokens = tokenize_canonical_glycan(rewritten_glycan)
        derived_components = infer_composition(rewritten_tokens)
        derived_family = infer_family(rewritten_tokens, derived_components)
        synthetic_record_id = (
            f"synthetic::{row_string(query, 'record_id')}::{template_family}"
        )
        candidate_record: dict[str, object] = {
            "record_id": synthetic_record_id,
            "canonical_glycan": rewritten_glycan,
            "family": derived_family,
            "components": derived_components,
            "branch_count": infer_branch_count(rewritten_glycan),
            "length": float(len(rewritten_tokens)),
            "mass": row_float(template, "mass"),
            "motifs": row_string_list(template, "motifs"),
        }
        return CandidateResult(
            method="family_aware_prototype",
            query_id=row_string(query, "record_id"),
            candidate_id=synthetic_record_id,
            candidate_glycan=row_string(candidate_record, "canonical_glycan"),
            score=1.0,
            candidate_record=candidate_record,
        )


class FamilyRepresentationGenerator:
    """Render a family-conditioned structural prototype from query features."""

    def __init__(
        self,
        train_records: pd.DataFrame,
        seed: int = 7,
        config: FamilyRepresentationConfig | None = None,
    ) -> None:
        self.train_records = train_records.reset_index(drop=True)
        self.random = random.Random(seed)
        self.config = config or FamilyRepresentationConfig()
        supported_mass_strategies = {"family_mean", "query_mass"}
        if self.config.mass_strategy not in supported_mass_strategies:
            raise ValueError(
                "Unsupported mass strategy "
                f"{self.config.mass_strategy!r}; expected one of "
                f"{sorted(supported_mass_strategies)}"
            )

    def _parse_family_components(self, family: str) -> list[str]:
        return [token for token in family.split("+") if token]

    def _ordered_target_tokens(self, query: pd.Series) -> list[str]:
        family_tokens = [
            token for token in row_string(query, "family").split("+") if token
        ]
        components = row_components(query)
        ordered: list[str] = []
        for token in family_tokens:
            count = max(1, int(components.get(token, 1)))
            ordered.extend([token] * count)
        seen = set(family_tokens)
        for token, count in sorted(components.items()):
            if token in seen:
                continue
            ordered.extend([token] * max(1, int(count)))
        if ordered:
            return ordered
        return family_tokens or [row_string(query, "family") or "unknown"]

    def _reference_tokens(self, target_family: str) -> list[str]:
        """Use in-family examples as lexical templates for token ordering."""

        reference_records = self._reference_family_records(target_family)
        if reference_records.empty:
            return ["unknown"]
        reference_row = reference_records.iloc[
            self.random.randrange(len(reference_records))
        ]
        reference_components = row_components(reference_row)
        ordered: list[str] = []
        for token, count in sorted(reference_components.items()):
            ordered.extend([token] * max(1, int(count)))
        if ordered:
            return ordered
        reference_tokens = tokenize_canonical_glycan(
            row_string(reference_row, "canonical_glycan")
        )
        if reference_tokens:
            return reference_tokens
        fallback_family = row_string(reference_row, "family")
        return [fallback_family or "unknown"]

    def _non_target_reference_tokens(self, target_family: str) -> list[str]:
        """Fallback token source used by ablations that disable family cues."""

        non_target_records = self.train_records[
            self.train_records["family"] != target_family
        ]
        if non_target_records.empty:
            return self._reference_tokens(target_family)
        reference_row = non_target_records.iloc[
            self.random.randrange(len(non_target_records))
        ]
        reference_components = row_components(reference_row)
        ordered: list[str] = []
        for token, count in sorted(reference_components.items()):
            ordered.extend([token] * max(1, int(count)))
        if ordered:
            return ordered
        reference_tokens = tokenize_canonical_glycan(
            row_string(reference_row, "canonical_glycan")
        )
        if reference_tokens:
            return reference_tokens
        fallback_family = row_string(reference_row, "family")
        return [fallback_family or "unknown"]

    def _render_glycan(self, tokens: list[str], branch_count: int) -> str:
        """Render a toy tree-like glycan string from ordered tokens."""

        if not tokens:
            return "unknown"
        root = tokens[0]
        branches = max(0, branch_count)
        for index, token in enumerate(tokens[1:], start=1):
            # Early tokens become branches; later tokens extend the backbone.
            if index <= branches:
                root = f"{root}[{token}]"
            else:
                root = f"{root}({token})"
        return root

    def _reference_family_records(self, target_family: str) -> pd.DataFrame:
        """Return in-family rows or the nearest family as a backoff."""

        same_family = self.train_records[self.train_records["family"] == target_family]
        if not same_family.empty:
            return same_family

        target_components = set(self._parse_family_components(target_family))
        best_overlap = -1.0
        best_family = ""
        for family in self.train_records["family"].astype(str).unique().tolist():
            family_components = set(self._parse_family_components(family))
            union = target_components | family_components
            overlap = (
                float(len(target_components & family_components)) / float(len(union))
                if union
                else 0.0
            )
            if overlap > best_overlap:
                best_overlap = overlap
                best_family = family
        if not best_family:
            return self.train_records
        return self.train_records[self.train_records["family"] == best_family]

    def _template_mass(self, target_family: str) -> float:
        reference_records = self._reference_family_records(target_family)
        if reference_records.empty:
            return 0.0
        return float(reference_records["mass"].astype(float).mean())

    def _reference_branch_count(self, target_family: str) -> int:
        reference_records = self._reference_family_records(target_family)
        if reference_records.empty:
            return 0
        branch_mean = float(reference_records["branch_count"].astype(float).mean())
        return max(0, int(round(branch_mean)))

    def _resolve_mass(self, query: pd.Series, target_family: str) -> float:
        if self.config.mass_strategy == "query_mass":
            return row_float(query, "mass")
        return self._template_mass(target_family)

    def generate_one(self, query: pd.Series) -> CandidateResult:
        """Generate one family-representation candidate for a query row."""

        target_family = row_string(query, "family")
        branch_count = (
            row_int(query, "branch_count")
            if self.config.use_branch_conditioning
            else self._reference_branch_count(target_family)
        )
        target_tokens = (
            self._ordered_target_tokens(query)
            if self.config.use_family_conditioning
            else self._non_target_reference_tokens(target_family)
        )
        generated_glycan = self._render_glycan(target_tokens, branch_count)
        generated_tokens = tokenize_canonical_glycan(generated_glycan)
        generated_components = infer_composition(generated_tokens)
        generated_family = infer_family(generated_tokens, generated_components)
        synthetic_record_id = (
            f"{self.config.method_name}::{row_string(query, 'record_id')}::"
            f"{self.random.randrange(10_000)}"
        )
        candidate_record: dict[str, object] = {
            "record_id": synthetic_record_id,
            "canonical_glycan": generated_glycan,
            "family": generated_family,
            "components": generated_components,
            "branch_count": infer_branch_count(generated_glycan),
            "length": float(len(generated_tokens)),
            "mass": self._resolve_mass(query, target_family),
            "motifs": row_string_list(query, "motifs"),
        }
        return CandidateResult(
            method=self.config.method_name,
            query_id=row_string(query, "record_id"),
            candidate_id=synthetic_record_id,
            candidate_glycan=generated_glycan,
            score=1.0,
            candidate_record=candidate_record,
        )


def aggregate_unique_candidates(
    candidates: list[CandidateResult],
) -> list[CandidateResult]:
    """Preserve candidate order while removing duplicate candidate ids."""

    deduped: dict[str, CandidateResult] = {}
    for candidate in candidates:
        deduped.setdefault(candidate.candidate_id, candidate)
    return list(deduped.values())
