from __future__ import annotations

"""Tests for Stage 4 ablation variants and their expected behavior changes."""

from pathlib import Path

import pandas as pd

from polymimic.eval.benchmark import mask_query_records, run_stage4_ablation
from polymimic.eval.metrics import topology_depth, topology_depth_accuracy
from polymimic.models.constraint_method import (
    FamilyRepresentationConfig,
    FamilyRepresentationGenerator,
    RerankerWeights,
)


def _build_train_records() -> pd.DataFrame:
    """Create a train split with enough variation for ablation comparisons."""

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
                "canonical_glycan": "Fuc[Man](GlcNAc)",
                "family": "Fuc+GlcNAc+Man",
                "components": {"Fuc": 1, "Man": 1, "GlcNAc": 1},
                "branch_count": 1,
                "length": 3.0,
                "mass": 120.0,
                "motifs": ["m2"],
            },
            {
                "record_id": "T3",
                "canonical_glycan": "GalNAc[GlcNAc](GalNAc)",
                "family": "GalNAc+GlcNAc",
                "components": {"GalNAc": 2, "GlcNAc": 1},
                "branch_count": 1,
                "length": 3.0,
                "mass": 110.0,
                "motifs": ["m3"],
            },
        ]
    )


def _build_query_records() -> pd.DataFrame:
    """Create a query split that exercises family, branch, and mass controls."""

    return pd.DataFrame(
        [
            {
                "record_id": "Q1",
                "canonical_glycan": "GalNAc[GlcNAc](GlcNAc)",
                "family": "GalNAc+GlcNAc",
                "components": {"GalNAc": 1, "GlcNAc": 2},
                "branch_count": 1,
                "length": 3.0,
                "mass": 145.0,
                "motifs": ["mq"],
            }
        ]
    )


def test_no_family_ablation_changes_family_target() -> None:
    """Disabling family conditioning should change the produced family label."""

    train_records = _build_train_records()
    query = _build_query_records().iloc[0]

    full_generator = FamilyRepresentationGenerator(train_records, seed=7)
    no_family_generator = FamilyRepresentationGenerator(
        train_records,
        seed=7,
        config=FamilyRepresentationConfig(
            method_name="family_representation_no_family",
            use_family_conditioning=False,
        ),
    )

    full_candidate = full_generator.generate_one(query)
    no_family_candidate = no_family_generator.generate_one(query)

    assert full_candidate.candidate_record is not None
    assert no_family_candidate.candidate_record is not None
    full_family = full_candidate.candidate_record["family"]
    no_family = no_family_candidate.candidate_record["family"]
    assert isinstance(full_family, str)
    assert isinstance(no_family, str)
    assert full_family == "GalNAc+GlcNAc"
    assert no_family != "GalNAc+GlcNAc"


def test_no_branch_ablation_changes_rendered_branch_count() -> None:
    """Disabling branch conditioning should change rendered branch count."""

    train_records = _build_train_records()
    query = _build_query_records().iloc[0].copy()
    query["branch_count"] = 2

    full_generator = FamilyRepresentationGenerator(train_records, seed=7)
    no_branch_generator = FamilyRepresentationGenerator(
        train_records,
        seed=7,
        config=FamilyRepresentationConfig(
            method_name="family_representation_no_branch",
            use_branch_conditioning=False,
        ),
    )

    full_candidate = full_generator.generate_one(query)
    no_branch_candidate = no_branch_generator.generate_one(query)

    assert full_candidate.candidate_record is not None
    assert no_branch_candidate.candidate_record is not None
    full_branch_count = full_candidate.candidate_record["branch_count"]
    no_branch_count = no_branch_candidate.candidate_record["branch_count"]
    assert isinstance(full_branch_count, int)
    assert isinstance(no_branch_count, int)
    assert full_branch_count == 2
    assert no_branch_count == 1


def test_mass_query_ablation_uses_query_mass() -> None:
    """The diagnostic mass-query variant should copy the query-side mass."""

    train_records = _build_train_records()
    query = _build_query_records().iloc[0]

    full_generator = FamilyRepresentationGenerator(train_records, seed=7)
    query_mass_generator = FamilyRepresentationGenerator(
        train_records,
        seed=7,
        config=FamilyRepresentationConfig(
            method_name="family_representation_mass_query",
            mass_strategy="query_mass",
        ),
    )

    full_candidate = full_generator.generate_one(query)
    query_mass_candidate = query_mass_generator.generate_one(query)

    assert full_candidate.candidate_record is not None
    assert query_mass_candidate.candidate_record is not None
    full_mass = full_candidate.candidate_record["mass"]
    query_mass = query_mass_candidate.candidate_record["mass"]
    assert isinstance(full_mass, float)
    assert isinstance(query_mass, float)
    assert full_mass == 110.0
    assert query_mass == 145.0


def test_mask_query_records_hides_only_requested_field() -> None:
    """Masked-field diagnostics should preserve query ids for evaluation."""

    query_records = _build_query_records()

    no_components = mask_query_records(query_records, "no_components")
    no_branch = mask_query_records(query_records, "no_branch")
    no_family = mask_query_records(query_records, "no_family")

    assert no_components.loc[0, "record_id"] == "Q1"
    assert no_components.loc[0, "components"] == {}
    assert no_components.loc[0, "family"] == "GalNAc+GlcNAc"
    assert no_branch.loc[0, "branch_count"] == 0
    assert no_branch.loc[0, "family"] == "GalNAc+GlcNAc"
    assert no_family.loc[0, "family"] == "unknown"
    assert no_family.loc[0, "components"] == {"GalNAc": 1, "GlcNAc": 2}


def test_topology_depth_accuracy_uses_nested_branch_structure() -> None:
    """Topology depth should detect nesting beyond branch-count equality."""

    assert topology_depth("A[B[C]]") == 2
    assert topology_depth("A[B][C]") == 1
    assert topology_depth_accuracy("A[B[C]]", "A[B][C]") == 0.5


def test_stage4_ablation_runner_writes_comparison_artifacts(tmp_path: Path) -> None:
    """The ablation runner should emit the expected output bundle."""

    train_records = _build_train_records()
    query_records = _build_query_records()

    train_path = tmp_path / "train.jsonl"
    query_path = tmp_path / "query.jsonl"
    train_records.to_json(train_path, orient="records", lines=True)
    query_records.to_json(query_path, orient="records", lines=True)

    output_paths = run_stage4_ablation(
        train_path=train_path,
        query_path=query_path,
        output_dir=tmp_path / "stage4",
        seeds=[7],
        reranker_weights=RerankerWeights(),
    )

    seed_summary = pd.read_json(output_paths["seed_summary"], lines=True)
    ablation_comparison = pd.read_json(output_paths["ablation_comparison"], lines=True)
    masked_summary = pd.read_json(output_paths["masked_seed_summary"], lines=True)
    masked_comparison = pd.read_json(output_paths["masked_comparison"], lines=True)

    expected_methods = {
        "constraint_aware",
        "family_aware_prototype",
        "family_representation",
        "family_representation_no_family",
        "family_representation_no_branch",
        "family_representation_mass_query",
    }
    assert expected_methods.issubset(set(seed_summary["method"].astype(str).tolist()))
    assert set(ablation_comparison["baseline_method"].astype(str).tolist()) == {
        "family_representation"
    }
    assert set(ablation_comparison["candidate_method"].astype(str).tolist()) == {
        "family_aware_prototype",
        "family_representation_no_family",
        "family_representation_no_branch",
        "family_representation_mass_query",
    }
    assert {
        "family_representation_mask_no_components",
        "family_representation_mask_no_branch",
        "family_representation_mask_no_family",
    }.issubset(set(masked_summary["method"].astype(str).tolist()))
    assert set(masked_comparison["baseline_method"].astype(str).tolist()) == {
        "family_representation"
    }


def test_stage4_branch_ablation_becomes_visible_in_branch_accuracy(
    tmp_path: Path,
) -> None:
    train_records = _build_train_records()
    query_records = _build_query_records().copy()
    query_records.loc[0, "branch_count"] = 2

    train_path = tmp_path / "train.jsonl"
    query_path = tmp_path / "query.jsonl"
    train_records.to_json(train_path, orient="records", lines=True)
    query_records.to_json(query_path, orient="records", lines=True)

    output_paths = run_stage4_ablation(
        train_path=train_path,
        query_path=query_path,
        output_dir=tmp_path / "stage4",
        seeds=[7],
        reranker_weights=RerankerWeights(),
    )

    seed_summary = pd.read_json(output_paths["seed_summary"], lines=True)
    full_row = seed_summary[seed_summary["method"] == "family_representation"].iloc[0]
    no_branch_row = seed_summary[
        seed_summary["method"] == "family_representation_no_branch"
    ].iloc[0]

    assert float(full_row["branch_accuracy"]) == 1.0
    assert float(no_branch_row["branch_accuracy"]) == 0.5
    assert "topology_depth_accuracy" in seed_summary.columns
