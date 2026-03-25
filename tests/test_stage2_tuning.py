from __future__ import annotations

"""Tests for Stage 2 reranker tuning and summary behavior."""

import pandas as pd

from polymimic.eval.benchmark import benchmark_methods_multi_seed, select_best_config
from polymimic.models.common import CandidateResult
from polymimic.models.constraint_method import ConstraintAwareReranker, RerankerWeights


def _build_train_records() -> pd.DataFrame:
    """Create a tiny train split with enough variation for reranker tests."""

    return pd.DataFrame(
        [
            {
                "record_id": "T1",
                "canonical_glycan": "A[B]",
                "family": "F1",
                "components": {"A": 1, "B": 1},
                "branch_count": 1,
                "length": 2.0,
                "mass": 100.0,
                "motifs": ["m1"],
            },
            {
                "record_id": "T2",
                "canonical_glycan": "A[C]",
                "family": "F2",
                "components": {"A": 1, "C": 1},
                "branch_count": 3,
                "length": 2.0,
                "mass": 108.0,
                "motifs": ["m2"],
            },
            {
                "record_id": "T3",
                "canonical_glycan": "D[E]",
                "family": "F1",
                "components": {"D": 1, "E": 1},
                "branch_count": 1,
                "length": 2.0,
                "mass": 140.0,
                "motifs": ["m3"],
            },
        ]
    )


def _build_query_records() -> pd.DataFrame:
    """Create a tiny query split aligned to the train fixture above."""

    return pd.DataFrame(
        [
            {
                "record_id": "Q1",
                "canonical_glycan": "A[C]",
                "family": "F2",
                "components": {"A": 1, "C": 1},
                "branch_count": 3,
                "length": 2.0,
                "mass": 108.0,
                "motifs": ["m2"],
            },
            {
                "record_id": "Q2",
                "canonical_glycan": "A[B]",
                "family": "F1",
                "components": {"A": 1, "B": 1},
                "branch_count": 1,
                "length": 2.0,
                "mass": 100.0,
                "motifs": ["m1"],
            },
        ]
    )


def test_constraint_aware_reranker_uses_configurable_weights() -> None:
    """Changing the weight profile should change the selected candidate."""

    train_records = _build_train_records()
    query = pd.Series(
        {
            "record_id": "QX",
            "canonical_glycan": "A[C]",
            "family": "F2",
            "components": {"A": 1, "C": 1},
            "branch_count": 3,
            "length": 2.0,
            "mass": 108.0,
            "motifs": ["m2"],
        }
    )
    candidates = [
        CandidateResult(
            method="rule_based",
            query_id="QX",
            candidate_id="T1",
            candidate_glycan="A[B]",
            score=2.0,
        ),
        CandidateResult(
            method="graph_retrieval",
            query_id="QX",
            candidate_id="T2",
            candidate_glycan="A[C]",
            score=0.1,
        ),
    ]

    default_choice = ConstraintAwareReranker(train_records).rerank(query, candidates)
    retrieval_heavy_choice = ConstraintAwareReranker(
        train_records,
        weights=RerankerWeights(
            component_overlap=0.0,
            family_match=0.0,
            branch_similarity=0.0,
            motif_overlap=0.0,
            retrieval_score=10.0,
        ),
    ).rerank(query, candidates)

    assert default_choice.candidate_id == "T2"
    assert retrieval_heavy_choice.candidate_id == "T1"


def test_multi_seed_benchmark_outputs_family_and_sanity_reports() -> None:
    """Stage 2 benchmarking should emit the extra summary reports it relies on."""

    train_records = _build_train_records()
    query_records = _build_query_records()

    (
        prediction_detail,
        seed_summary,
        stability_summary,
        family_control_report,
        sanity_audit_report,
    ) = benchmark_methods_multi_seed(
        train_records,
        query_records,
        seeds=[3, 11],
        reranker_weights=RerankerWeights(),
    )

    assert set(prediction_detail["seed"].astype(int).tolist()) == {3, 11}
    assert set(seed_summary["seed"].astype(int).tolist()) == {3, 11}
    assert not stability_summary.empty

    assert "query_family" in family_control_report.columns
    assert "dominant_candidate_family" in family_control_report.columns
    assert "dominant_family_rate" in family_control_report.columns

    checks = set(sanity_audit_report["check"].astype(str).tolist())
    assert "duplicate_rate" in checks
    assert "self_retrieval_rate" in checks
    assert "train_query_overlap_self_hit_rate" in checks


def test_select_best_config_returns_weighted_objective_payload() -> None:
    """The Stage 2 selector should return a self-contained config payload."""

    aggregate_summary = pd.DataFrame(
        [
            {
                "method": "constraint_aware",
                "metric": "constraint_satisfaction",
                "mean": 0.8,
                "std": 0.01,
            },
            {
                "method": "constraint_aware",
                "metric": "target_family",
                "mean": 0.7,
                "std": 0.02,
            },
            {
                "method": "constraint_aware",
                "metric": "mass_utility",
                "mean": 0.6,
                "std": 0.03,
            },
            {
                "method": "constraint_aware",
                "metric": "diversity",
                "mean": 0.5,
                "std": 0.04,
            },
        ]
    )
    weights = RerankerWeights(
        component_overlap=2.0,
        family_match=1.5,
        branch_similarity=1.0,
        motif_overlap=1.0,
        retrieval_score=0.25,
    )

    best = select_best_config(
        aggregate_summary,
        weights=weights,
        seeds=[7, 13, 29],
        use_branch=True,
        use_motif=True,
    )

    assert best["method"] == "constraint_aware"
    assert best["seeds"] == [7, 13, 29]
    assert best["use_branch"] is True
    assert best["use_motif"] is True
    objective_value = best.get("objective", 0.0)
    assert isinstance(objective_value, (int, float))
    assert float(objective_value) > 0.0
