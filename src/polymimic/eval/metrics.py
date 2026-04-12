from __future__ import annotations

"""Evaluation metrics and summary builders for benchmark artifacts."""

import pandas as pd

from ..models.common import (
    CandidateResult,
    row_components,
    row_float,
    row_int,
    row_string,
)


def _balanced_brackets(glycan: str) -> bool:
    return glycan.count("[") == glycan.count("]")


def topology_depth(glycan: str) -> int:
    """Return the maximum square-bracket nesting depth in a glycan-like string."""

    depth = 0
    max_depth = 0
    for char in glycan:
        if char == "[":
            depth += 1
            max_depth = max(max_depth, depth)
        elif char == "]":
            depth = max(0, depth - 1)
    return max_depth


def validity_score(candidate_glycan: str) -> float:
    """Return 1 when the candidate string is non-empty and bracket-balanced."""

    return 1.0 if candidate_glycan and _balanced_brackets(candidate_glycan) else 0.0


def component_jaccard(
    query_components: dict[str, int], candidate_components: dict[str, int]
) -> float:
    keys = set(query_components) | set(candidate_components)
    if not keys:
        return 1.0
    intersection = 0.0
    union = 0.0
    for key in keys:
        q_value = float(query_components.get(key, 0))
        c_value = float(candidate_components.get(key, 0))
        intersection += min(q_value, c_value)
        union += max(q_value, c_value)
    return intersection / union if union else 1.0


def novelty_score(candidate_id: str, train_ids: set[str]) -> float:
    return 0.0 if candidate_id in train_ids else 1.0


def diversity_score(candidate_ids: list[str]) -> float:
    if not candidate_ids:
        return 0.0
    return len(set(candidate_ids)) / len(candidate_ids)


def target_family_score(query_family: str, candidate_family: str) -> float:
    return 1.0 if query_family == candidate_family else 0.0


def mass_accuracy(query_mass: float, candidate_mass: float) -> float:
    return 1.0 / (1.0 + abs(query_mass - candidate_mass))


def branch_count_accuracy(query_branch: int, candidate_branch: int) -> float:
    return 1.0 / (1.0 + abs(query_branch - candidate_branch))


def topology_depth_accuracy(query_glycan: str, candidate_glycan: str) -> float:
    return 1.0 / (
        1.0 + abs(topology_depth(query_glycan) - topology_depth(candidate_glycan))
    )


def _column_mean_as_float(group: pd.DataFrame, column: str) -> float:
    values = [float(value) for value in group[column].astype(float).tolist()]
    if not values:
        return 0.0
    return sum(values) / len(values)


def evaluate_predictions(
    predictions: list[CandidateResult],
    query_records: pd.DataFrame,
    train_records: pd.DataFrame,
) -> pd.DataFrame:
    """Score prediction rows against query and train-side reference records."""

    train_ids = set(train_records["record_id"].astype(str).tolist())
    by_candidate_id = {
        str(row["record_id"]): row for _, row in train_records.iterrows()
    }
    by_query_id = {str(row["record_id"]): row for _, row in query_records.iterrows()}
    rows: list[dict[str, float | str]] = []
    for prediction in predictions:
        query = by_query_id[prediction.query_id]
        candidate = prediction.candidate_record
        if candidate is None:
            candidate = by_candidate_id.get(prediction.candidate_id)
        if candidate is None:
            continue
        rows.append(
            {
                "method": prediction.method,
                "query_id": prediction.query_id,
                "candidate_id": prediction.candidate_id,
                "query_family": row_string(query, "family"),
                "candidate_family": row_string(candidate, "family"),
                "validity": validity_score(prediction.candidate_glycan),
                "constraint_satisfaction": component_jaccard(
                    row_components(query), row_components(candidate)
                ),
                "novelty": novelty_score(prediction.candidate_id, train_ids),
                "target_family": target_family_score(
                    row_string(query, "family"), row_string(candidate, "family")
                ),
                "mass_utility": mass_accuracy(
                    row_float(query, "mass"), row_float(candidate, "mass")
                ),
                "branch_accuracy": branch_count_accuracy(
                    row_int(query, "branch_count"),
                    row_int(candidate, "branch_count"),
                ),
                "topology_depth_accuracy": topology_depth_accuracy(
                    row_string(query, "canonical_glycan"),
                    row_string(candidate, "canonical_glycan"),
                ),
                "is_self_retrieval": 1.0
                if prediction.query_id == prediction.candidate_id
                else 0.0,
            }
        )
    return pd.DataFrame(rows)


def summarize_metrics(prediction_metrics: pd.DataFrame) -> pd.DataFrame:
    """Aggregate per-prediction metrics into per-method averages."""

    if prediction_metrics.empty:
        return pd.DataFrame(
            columns=[
                "method",
                "validity",
                "constraint_satisfaction",
                "novelty",
                "target_family",
                "mass_utility",
                "branch_accuracy",
                "topology_depth_accuracy",
                "diversity",
                "self_retrieval_rate",
            ]
        )
    summary_rows: list[dict[str, float | str]] = []
    for method, group in prediction_metrics.groupby("method"):
        summary_rows.append(
            {
                "method": str(method),
                "validity": _column_mean_as_float(group, "validity"),
                "constraint_satisfaction": _column_mean_as_float(
                    group, "constraint_satisfaction"
                ),
                "novelty": _column_mean_as_float(group, "novelty"),
                "target_family": _column_mean_as_float(group, "target_family"),
                "mass_utility": _column_mean_as_float(group, "mass_utility"),
                "branch_accuracy": _column_mean_as_float(group, "branch_accuracy"),
                "topology_depth_accuracy": _column_mean_as_float(
                    group, "topology_depth_accuracy"
                ),
                "diversity": diversity_score(
                    group["candidate_id"].astype(str).tolist()
                ),
                "self_retrieval_rate": _column_mean_as_float(
                    group, "is_self_retrieval"
                ),
            }
        )
    return pd.DataFrame(summary_rows)


def summarize_family_control(prediction_metrics: pd.DataFrame) -> pd.DataFrame:
    """Summarize control behavior grouped by query family and method."""

    columns = [
        "method",
        "query_family",
        "n_queries",
        "target_family_rate",
        "constraint_satisfaction",
        "mass_utility",
        "branch_accuracy",
        "topology_depth_accuracy",
        "diversity",
        "dominant_candidate_family",
        "dominant_family_rate",
    ]
    if prediction_metrics.empty:
        return pd.DataFrame(columns=columns)

    rows: list[dict[str, float | str]] = []
    for (method, query_family), group in prediction_metrics.groupby(
        ["method", "query_family"]
    ):
        candidate_families = group["candidate_family"].astype(str).tolist()
        family_counts: dict[str, int] = {}
        for family in candidate_families:
            family_counts[family] = family_counts.get(family, 0) + 1
        dominant_family = ""
        dominant_rate = 0.0
        if family_counts:
            dominant_family, dominant_count = max(
                family_counts.items(), key=lambda item: item[1]
            )
            dominant_rate = float(dominant_count) / float(len(candidate_families))

        rows.append(
            {
                "method": str(method),
                "query_family": str(query_family),
                "n_queries": int(len(group)),
                "target_family_rate": _column_mean_as_float(group, "target_family"),
                "constraint_satisfaction": _column_mean_as_float(
                    group, "constraint_satisfaction"
                ),
                "mass_utility": _column_mean_as_float(group, "mass_utility"),
                "branch_accuracy": _column_mean_as_float(group, "branch_accuracy"),
                "topology_depth_accuracy": _column_mean_as_float(
                    group, "topology_depth_accuracy"
                ),
                "diversity": diversity_score(
                    group["candidate_id"].astype(str).tolist()
                ),
                "dominant_candidate_family": dominant_family,
                "dominant_family_rate": dominant_rate,
            }
        )
    return pd.DataFrame(rows)


def build_sanity_audit(
    prediction_metrics: pd.DataFrame,
    train_records: pd.DataFrame,
    query_records: pd.DataFrame,
) -> pd.DataFrame:
    """Compute reviewer-facing sanity checks for leakage and collapse patterns."""

    columns = ["method", "check", "value"]
    if prediction_metrics.empty:
        return pd.DataFrame(columns=columns)

    train_ids = set(train_records["record_id"].astype(str).tolist())
    query_ids = set(query_records["record_id"].astype(str).tolist())
    overlap = train_ids & query_ids

    rows: list[dict[str, float | str]] = []
    for method, group in prediction_metrics.groupby("method"):
        candidate_ids = group["candidate_id"].astype(str).tolist()
        unique_ratio = diversity_score(candidate_ids)
        duplicate_rate = 1.0 - unique_ratio
        self_retrieval_rate = _column_mean_as_float(group, "is_self_retrieval")
        family_target_rate = _column_mean_as_float(group, "target_family")
        high_mass_error_rate = float(
            ((1.0 - group["mass_utility"].astype(float)) > 0.20).mean()
        )
        branch_accuracy = _column_mean_as_float(group, "branch_accuracy")
        topology_depth_accuracy_value = _column_mean_as_float(
            group, "topology_depth_accuracy"
        )
        overlap_self_hits = float(
            group[
                group["query_id"].astype(str).isin(overlap)
                & (group["query_id"].astype(str) == group["candidate_id"].astype(str))
            ].shape[0]
        )
        overlap_count = float(max(1, len(overlap)))
        overlap_self_hit_rate = overlap_self_hits / overlap_count if overlap else 0.0

        rows.extend(
            [
                {
                    "method": str(method),
                    "check": "duplicate_rate",
                    "value": duplicate_rate,
                },
                {
                    "method": str(method),
                    "check": "self_retrieval_rate",
                    "value": self_retrieval_rate,
                },
                {
                    "method": str(method),
                    "check": "family_target_rate",
                    "value": family_target_rate,
                },
                {
                    "method": str(method),
                    "check": "high_mass_error_rate",
                    "value": high_mass_error_rate,
                },
                {
                    "method": str(method),
                    "check": "branch_accuracy",
                    "value": branch_accuracy,
                },
                {
                    "method": str(method),
                    "check": "topology_depth_accuracy",
                    "value": topology_depth_accuracy_value,
                },
                {
                    "method": str(method),
                    "check": "train_query_overlap_self_hit_rate",
                    "value": overlap_self_hit_rate,
                },
            ]
        )
    return pd.DataFrame(rows)


def compare_method_to_baseline(
    seed_summary: pd.DataFrame,
    candidate_method: str,
    baseline_method: str,
) -> pd.DataFrame:
    columns = [
        "metric",
        "candidate_method",
        "baseline_method",
        "candidate_mean",
        "baseline_mean",
        "delta",
    ]
    if seed_summary.empty:
        return pd.DataFrame(columns=columns)

    candidate_rows = seed_summary[seed_summary["method"] == candidate_method]
    baseline_rows = seed_summary[seed_summary["method"] == baseline_method]
    if candidate_rows.empty or baseline_rows.empty:
        return pd.DataFrame(columns=columns)

    metrics = [
        "validity",
        "constraint_satisfaction",
        "novelty",
        "target_family",
        "mass_utility",
        "branch_accuracy",
        "topology_depth_accuracy",
        "diversity",
        "self_retrieval_rate",
    ]
    rows: list[dict[str, float | str]] = []
    for metric in metrics:
        if metric not in candidate_rows.columns or metric not in baseline_rows.columns:
            continue
        candidate_values = [
            float(value) for value in candidate_rows[metric].astype(float).tolist()
        ]
        baseline_values = [
            float(value) for value in baseline_rows[metric].astype(float).tolist()
        ]
        if not candidate_values or not baseline_values:
            continue
        candidate_mean = sum(candidate_values) / len(candidate_values)
        baseline_mean = sum(baseline_values) / len(baseline_values)
        rows.append(
            {
                "metric": metric,
                "candidate_method": candidate_method,
                "baseline_method": baseline_method,
                "candidate_mean": candidate_mean,
                "baseline_mean": baseline_mean,
                "delta": candidate_mean - baseline_mean,
            }
        )
    return pd.DataFrame(rows)
