from __future__ import annotations

"""CLI entry point for Stage 2 reranker tuning."""

import argparse
import itertools
import json
from pathlib import Path

import pandas as pd

from polymimic.eval.benchmark import (
    benchmark_methods_multi_seed,
    load_jsonl,
    select_best_config,
)
from polymimic.models.constraint_method import RerankerWeights


ROOT = Path(__file__).resolve().parents[1]


def _parse_float_list(value: str) -> list[float]:
    """Parse a comma-separated float list from the command line."""

    values = [item.strip() for item in value.split(",") if item.strip()]
    if not values:
        raise ValueError("Expected at least one numeric value")
    return [float(item) for item in values]


def _parse_int_list(value: str) -> list[int]:
    """Parse a comma-separated integer seed list from the command line."""

    values = [item.strip() for item in value.split(",") if item.strip()]
    if not values:
        raise ValueError("Expected at least one integer seed")
    return [int(item) for item in values]


def _weight_grid(
    component_weights: list[float],
    family_weights: list[float],
    branch_weights: list[float],
    motif_weights: list[float],
    retrieval_weights: list[float],
) -> list[RerankerWeights]:
    """Expand CLI-provided weight ranges into a tuning grid."""

    grid: list[RerankerWeights] = []
    for component, family, branch, motif, retrieval in itertools.product(
        component_weights,
        family_weights,
        branch_weights,
        motif_weights,
        retrieval_weights,
    ):
        grid.append(
            RerankerWeights(
                component_overlap=float(component),
                family_match=float(family),
                branch_similarity=float(branch),
                motif_overlap=float(motif),
                retrieval_score=float(retrieval),
            )
        )
    return grid


def main() -> None:
    """Run the Stage 2 parameter sweep and persist the best configuration."""

    parser = argparse.ArgumentParser(
        description="Run Stage 2 reranker tuning with multi-seed benchmarks"
    )
    parser.add_argument(
        "--train", type=Path, default=ROOT / "data/processed/train.jsonl"
    )
    parser.add_argument(
        "--query", type=Path, default=ROOT / "data/processed/validation.jsonl"
    )
    parser.add_argument(
        "--output-dir", type=Path, default=ROOT / "results/stage2_tuning"
    )
    parser.add_argument("--seeds", type=str, default="7,13,29")
    parser.add_argument("--component-weights", type=str, default="1.5,2.0,2.5")
    parser.add_argument("--family-weights", type=str, default="1.0,1.5,2.0")
    parser.add_argument("--branch-weights", type=str, default="0.5,1.0")
    parser.add_argument("--motif-weights", type=str, default="0.5,1.0")
    parser.add_argument("--retrieval-weights", type=str, default="0.1,0.25,0.5")
    parser.add_argument("--disable-branch", action="store_true")
    parser.add_argument("--disable-motif", action="store_true")
    args = parser.parse_args()

    seeds = _parse_int_list(args.seeds)
    component_weights = _parse_float_list(args.component_weights)
    family_weights = _parse_float_list(args.family_weights)
    branch_weights = _parse_float_list(args.branch_weights)
    motif_weights = _parse_float_list(args.motif_weights)
    retrieval_weights = _parse_float_list(args.retrieval_weights)
    use_branch = not args.disable_branch
    use_motif = not args.disable_motif

    train_records = load_jsonl(args.train)
    query_records = load_jsonl(args.query)

    sweep_rows: list[dict[str, object]] = []
    best_payload: dict[str, object] | None = None
    best_objective = float("-inf")
    best_prediction_detail: pd.DataFrame | None = None
    best_seed_summary: pd.DataFrame | None = None
    best_stability_summary: pd.DataFrame | None = None
    best_family_control: pd.DataFrame | None = None
    best_sanity_audit: pd.DataFrame | None = None

    for index, weights in enumerate(
        _weight_grid(
            component_weights,
            family_weights,
            branch_weights,
            motif_weights,
            retrieval_weights,
        )
    ):
        (
            prediction_detail,
            seed_summary,
            stability_summary,
            family_control_report,
            sanity_audit_report,
        ) = benchmark_methods_multi_seed(
            train_records,
            query_records,
            seeds=seeds,
            use_branch=use_branch,
            use_motif=use_motif,
            reranker_weights=weights,
        )

        best_for_config = select_best_config(
            stability_summary,
            weights=weights,
            seeds=seeds,
            use_branch=use_branch,
            use_motif=use_motif,
        )
        objective_value = best_for_config.get("objective", 0.0)
        objective = (
            float(objective_value) if isinstance(objective_value, (int, float)) else 0.0
        )
        config_id = f"config_{index:03d}"
        sweep_rows.append(
            {
                "config_id": config_id,
                "objective": objective,
                "reranker_weights": best_for_config["reranker_weights"],
                "metrics": best_for_config["metrics"],
            }
        )
        if objective > best_objective:
            best_objective = objective
            best_payload = {"config_id": config_id, **best_for_config}
            best_prediction_detail = prediction_detail
            best_seed_summary = seed_summary
            best_stability_summary = stability_summary
            best_family_control = family_control_report
            best_sanity_audit = sanity_audit_report

    if (
        best_payload is None
        or best_prediction_detail is None
        or best_seed_summary is None
        or best_stability_summary is None
        or best_family_control is None
        or best_sanity_audit is None
    ):
        raise RuntimeError("No tuning configuration was evaluated")

    args.output_dir.mkdir(parents=True, exist_ok=True)
    (args.output_dir / "sweep_results.json").write_text(
        json.dumps(sweep_rows, indent=2), encoding="utf-8"
    )
    (args.output_dir / "best_config.json").write_text(
        json.dumps(best_payload, indent=2), encoding="utf-8"
    )

    best_prediction_detail.to_json(
        args.output_dir / "prediction_metrics_best.jsonl", orient="records", lines=True
    )
    best_seed_summary.to_json(
        args.output_dir / "seed_summary_best.jsonl", orient="records", lines=True
    )
    best_stability_summary.to_json(
        args.output_dir / "stability_summary_best.jsonl", orient="records", lines=True
    )
    best_family_control.to_json(
        args.output_dir / "family_control_best.jsonl", orient="records", lines=True
    )
    best_sanity_audit.to_json(
        args.output_dir / "sanity_audit_best.jsonl", orient="records", lines=True
    )


if __name__ == "__main__":
    main()
