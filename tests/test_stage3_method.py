from __future__ import annotations

"""Tests for Stage 3 family-aware method behavior and artifact writing."""

import pandas as pd
from pathlib import Path

from polymimic.eval.benchmark import run_stage3_method
from polymimic.models.constraint_method import (
    FamilyAwarePrototypeGenerator,
    FamilyRepresentationGenerator,
    RerankerWeights,
)


def _build_train_records() -> pd.DataFrame:
    """Create a minimal train split for family-aware generation tests."""

    return pd.DataFrame(
        [
            {
                "record_id": "T1",
                "canonical_glycan": "Gal(Glc)",
                "family": "Gal+Glc",
                "components": {"Gal": 1, "Glc": 1},
                "branch_count": 1,
                "length": 2.0,
                "mass": 100.0,
                "motifs": ["m1"],
            },
            {
                "record_id": "T2",
                "canonical_glycan": "Fuc(Man)",
                "family": "Fuc+Man",
                "components": {"Fuc": 1, "Man": 1},
                "branch_count": 1,
                "length": 2.0,
                "mass": 120.0,
                "motifs": ["m2"],
            },
        ]
    )


def _build_query_records() -> pd.DataFrame:
    """Create a query split whose family is absent from the train fixture."""

    return pd.DataFrame(
        [
            {
                "record_id": "Q1",
                "canonical_glycan": "GalNAc(GlcNAc)",
                "family": "GalNAc+GlcNAc",
                "components": {"GalNAc": 1, "GlcNAc": 1},
                "branch_count": 1,
                "length": 2.0,
                "mass": 118.0,
                "motifs": ["mq"],
            }
        ]
    )


def test_family_aware_generator_targets_query_family() -> None:
    """The prototype generator should rewrite templates toward the query family."""

    generator = FamilyAwarePrototypeGenerator(_build_train_records(), seed=7)
    query = _build_query_records().iloc[0]

    candidate = generator.generate_one(query)

    assert candidate.method == "family_aware_prototype"
    assert candidate.candidate_record is not None
    assert candidate.candidate_record["family"] == "GalNAc+GlcNAc"
    assert candidate.candidate_record["components"] == {"GalNAc": 1, "GlcNAc": 1}
    assert candidate.candidate_record["mass"] == 100.0
    assert candidate.candidate_id.startswith("synthetic::Q1")


def test_family_representation_generator_builds_family_matching_record() -> None:
    """The family-representation generator should preserve the target family."""

    generator = FamilyRepresentationGenerator(_build_train_records(), seed=7)
    query = _build_query_records().iloc[0]

    candidate = generator.generate_one(query)

    assert candidate.method == "family_representation"
    assert candidate.candidate_record is not None
    assert candidate.candidate_record["family"] == "GalNAc+GlcNAc"
    assert candidate.candidate_record["components"] == {"GalNAc": 1, "GlcNAc": 1}
    assert candidate.candidate_record[
        "branch_count"
    ] == candidate.candidate_glycan.count("[")
    assert "GalNAc" in candidate.candidate_glycan
    assert "GlcNAc" in candidate.candidate_glycan


def test_stage3_method_changes_family_target_metric(tmp_path: Path) -> None:
    """Stage 3 artifacts should include stronger family-aware methods."""

    train_records = _build_train_records()
    query_records = _build_query_records()

    train_path = tmp_path / "train.jsonl"
    query_path = tmp_path / "query.jsonl"
    train_records.to_json(train_path, orient="records", lines=True)
    query_records.to_json(query_path, orient="records", lines=True)

    output_paths = run_stage3_method(
        train_path=train_path,
        query_path=query_path,
        output_dir=tmp_path / "stage3",
        seeds=[7],
        reranker_weights=RerankerWeights(),
    )

    seed_summary = pd.read_json(output_paths["seed_summary"], lines=True)

    family_aware = seed_summary[seed_summary["method"] == "family_aware_prototype"]
    family_representation = seed_summary[
        seed_summary["method"] == "family_representation"
    ]
    constraint_aware = seed_summary[seed_summary["method"] == "constraint_aware"]

    assert not family_aware.empty
    assert not family_representation.empty
    assert not constraint_aware.empty
    assert float(family_aware.iloc[0]["target_family"]) >= float(
        constraint_aware.iloc[0]["target_family"]
    )
    assert float(family_representation.iloc[0]["target_family"]) >= float(
        constraint_aware.iloc[0]["target_family"]
    )
    assert float(family_aware.iloc[0]["novelty"]) == 1.0
    assert float(family_representation.iloc[0]["novelty"]) == 1.0
