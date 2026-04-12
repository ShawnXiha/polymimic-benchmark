from __future__ import annotations

"""Benchmark orchestration for staged polysaccharide-mimicry experiments."""

import json
from dataclasses import dataclass, field
from pathlib import Path

import pandas as pd

from .metrics import (
    build_sanity_audit,
    compare_method_to_baseline,
    evaluate_predictions,
    summarize_family_control,
    summarize_metrics,
)
from ..models.baselines import (
    GraphRetrievalBaseline,
    RuleBasedBaseline,
    StringRetrievalBaseline,
)
from ..models.constraint_method import (
    ConstraintAwareReranker,
    FamilyRepresentationConfig,
    FamilyAwarePrototypeGenerator,
    FamilyRepresentationGenerator,
    RerankerWeights,
    aggregate_unique_candidates,
)


@dataclass(frozen=True, slots=True)
class BenchmarkConfig:
    """Seed and feature-toggle settings shared across benchmark runs."""

    seed: int = 7
    use_branch: bool = True
    use_motif: bool = True
    reranker_weights: RerankerWeights = field(default_factory=RerankerWeights)
    include_family_aware_method: bool = False


def _summary_with_seed(summary: pd.DataFrame, seed: int) -> pd.DataFrame:
    result = summary.copy()
    if result.empty:
        result = pd.DataFrame(columns=["method", "seed"])
    result["seed"] = int(seed)
    return result


def _family_summary_with_seed(family_summary: pd.DataFrame, seed: int) -> pd.DataFrame:
    result = family_summary.copy()
    if result.empty:
        result = pd.DataFrame(columns=["method", "query_family", "seed"])
    result["seed"] = int(seed)
    return result


def _sanity_with_seed(sanity: pd.DataFrame, seed: int) -> pd.DataFrame:
    result = sanity.copy()
    if result.empty:
        result = pd.DataFrame(columns=["method", "check", "value", "seed"])
    result["seed"] = int(seed)
    return result


def aggregate_seed_summaries(seed_summary: pd.DataFrame) -> pd.DataFrame:
    """Collapse per-seed summaries into mean/std/min/max stability tables."""

    columns = [
        "method",
        "metric",
        "mean",
        "std",
        "min",
        "max",
        "n_seeds",
    ]
    if seed_summary.empty:
        return pd.DataFrame(columns=columns)

    summary_rows: list[dict[str, float | str | int]] = []
    metric_columns = [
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
    for method, method_group in seed_summary.groupby("method"):
        for metric in metric_columns:
            if metric not in method_group.columns:
                continue
            values = [
                float(value) for value in method_group[metric].astype(float).tolist()
            ]
            if not values:
                continue
            mean = sum(values) / len(values)
            variance = sum((value - mean) ** 2 for value in values) / len(values)
            std = variance**0.5
            summary_rows.append(
                {
                    "method": str(method),
                    "metric": metric,
                    "mean": mean,
                    "std": std,
                    "min": min(values),
                    "max": max(values),
                    "n_seeds": int(len(values)),
                }
            )
    return pd.DataFrame(summary_rows)


def select_best_config(
    aggregate_summary: pd.DataFrame,
    weights: RerankerWeights,
    seeds: list[int],
    use_branch: bool,
    use_motif: bool,
    target_method: str = "constraint_aware",
) -> dict[str, object]:
    """Build a lightweight best-configuration record for Stage 2 outputs."""

    method_rows = aggregate_summary[aggregate_summary["method"] == target_method]
    metric_lookup: dict[str, dict[str, float]] = {}
    for _, row in method_rows.iterrows():
        metric_lookup[str(row["metric"])] = {
            "mean": float(row["mean"]),
            "std": float(row["std"]),
        }

    constraint_mean = metric_lookup.get("constraint_satisfaction", {}).get("mean", 0.0)
    family_mean = metric_lookup.get("target_family", {}).get("mean", 0.0)
    mass_mean = metric_lookup.get("mass_utility", {}).get("mean", 0.0)
    diversity_mean = metric_lookup.get("diversity", {}).get("mean", 0.0)
    objective = (
        0.45 * constraint_mean
        + 0.30 * family_mean
        + 0.20 * mass_mean
        + 0.05 * diversity_mean
    )

    return {
        "method": target_method,
        "seeds": [int(seed) for seed in seeds],
        "use_branch": bool(use_branch),
        "use_motif": bool(use_motif),
        "objective": objective,
        "metrics": metric_lookup,
        "reranker_weights": {
            "component_overlap": float(weights.component_overlap),
            "family_match": float(weights.family_match),
            "branch_similarity": float(weights.branch_similarity),
            "motif_overlap": float(weights.motif_overlap),
            "retrieval_score": float(weights.retrieval_score),
        },
    }


def benchmark_methods(
    train_records: pd.DataFrame,
    query_records: pd.DataFrame,
    config: BenchmarkConfig | None = None,
) -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    """Run the baseline benchmark for one seed and one toggle configuration."""

    resolved_config = config or BenchmarkConfig()
    rule_model = RuleBasedBaseline(train_records, seed=resolved_config.seed)
    string_model = StringRetrievalBaseline(train_records)
    graph_model = GraphRetrievalBaseline(train_records)
    reranker = ConstraintAwareReranker(
        train_records, weights=resolved_config.reranker_weights
    )
    family_aware_generator = None
    if resolved_config.include_family_aware_method:
        family_aware_generator = FamilyAwarePrototypeGenerator(
            train_records, seed=resolved_config.seed
        )

    all_predictions = []
    for _, query in query_records.iterrows():
        rule_prediction = rule_model.predict_one(query)
        string_prediction = string_model.predict_one(query)
        graph_prediction = graph_model.predict_one(query)
        # The reranker only sees retrieval outputs; it does not inspect the full
        # training pool directly at prediction time.
        reranked = reranker.rerank(
            query,
            aggregate_unique_candidates(
                [rule_prediction, string_prediction, graph_prediction]
            ),
            use_branch=resolved_config.use_branch,
            use_motif=resolved_config.use_motif,
        )
        all_predictions.extend(
            [rule_prediction, string_prediction, graph_prediction, reranked]
        )
        if family_aware_generator is not None:
            all_predictions.append(family_aware_generator.generate_one(query))

    prediction_metrics = evaluate_predictions(
        all_predictions, query_records, train_records
    )
    summary = summarize_metrics(prediction_metrics)
    family_control = summarize_family_control(prediction_metrics)
    sanity_audit = build_sanity_audit(prediction_metrics, train_records, query_records)
    return prediction_metrics, summary, family_control, sanity_audit


def benchmark_methods_multi_seed(
    train_records: pd.DataFrame,
    query_records: pd.DataFrame,
    seeds: list[int],
    use_branch: bool = True,
    use_motif: bool = True,
    reranker_weights: RerankerWeights | None = None,
) -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    """Repeat the baseline benchmark across seeds and aggregate the outputs."""

    if not seeds:
        raise ValueError("seeds must contain at least one value")
    all_prediction_metrics: list[pd.DataFrame] = []
    all_seed_summary: list[pd.DataFrame] = []
    all_family_control: list[pd.DataFrame] = []
    all_sanity_audit: list[pd.DataFrame] = []

    for seed in seeds:
        config = BenchmarkConfig(
            seed=int(seed),
            use_branch=use_branch,
            use_motif=use_motif,
            reranker_weights=reranker_weights or RerankerWeights(),
            include_family_aware_method=False,
        )
        prediction_metrics, summary, family_control, sanity_audit = benchmark_methods(
            train_records,
            query_records,
            config=config,
        )
        prediction_with_seed = prediction_metrics.copy()
        prediction_with_seed["seed"] = int(seed)
        all_prediction_metrics.append(prediction_with_seed)
        all_seed_summary.append(_summary_with_seed(summary, seed=int(seed)))
        all_family_control.append(
            _family_summary_with_seed(family_control, seed=int(seed))
        )
        all_sanity_audit.append(_sanity_with_seed(sanity_audit, seed=int(seed)))

    prediction_detail = pd.concat(all_prediction_metrics, ignore_index=True)
    seed_summary = pd.concat(all_seed_summary, ignore_index=True)
    family_control_report = pd.concat(all_family_control, ignore_index=True)
    sanity_audit_report = pd.concat(all_sanity_audit, ignore_index=True)
    stability_summary = aggregate_seed_summaries(seed_summary)
    return (
        prediction_detail,
        seed_summary,
        stability_summary,
        family_control_report,
        sanity_audit_report,
    )


def run_stage3_method(
    train_path: Path,
    query_path: Path,
    output_dir: Path,
    seeds: list[int],
    reranker_weights: RerankerWeights,
    use_branch: bool = True,
    use_motif: bool = True,
) -> dict[str, Path]:
    """Write Stage 3 method outputs, including family-aware variants."""

    train_records = load_jsonl(train_path)
    query_records = load_jsonl(query_path)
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
        reranker_weights=reranker_weights,
    )
    family_prediction_frames: list[pd.DataFrame] = []
    family_summary_frames: list[pd.DataFrame] = []
    family_control_frames: list[pd.DataFrame] = []
    family_sanity_frames: list[pd.DataFrame] = []
    for seed in seeds:
        config = BenchmarkConfig(
            seed=int(seed),
            use_branch=use_branch,
            use_motif=use_motif,
            reranker_weights=reranker_weights,
            include_family_aware_method=True,
        )
        prediction_metrics, summary, family_control, sanity_audit = benchmark_methods(
            train_records,
            query_records,
            config=config,
        )
        family_only = prediction_metrics[
            prediction_metrics["method"] == "family_aware_prototype"
        ].copy()
        family_only["seed"] = int(seed)
        family_prediction_frames.append(family_only)
        family_summary_frames.append(
            _summary_with_seed(
                summary[summary["method"] == "family_aware_prototype"],
                seed=int(seed),
            )
        )
        family_control_frames.append(
            _family_summary_with_seed(
                family_control[family_control["method"] == "family_aware_prototype"],
                seed=int(seed),
            )
        )
        family_sanity_frames.append(
            _sanity_with_seed(
                sanity_audit[sanity_audit["method"] == "family_aware_prototype"],
                seed=int(seed),
            )
        )

        family_rep_generator = FamilyRepresentationGenerator(
            train_records,
            seed=int(seed),
        )
        family_rep_predictions = [
            family_rep_generator.generate_one(query)
            for _, query in query_records.iterrows()
        ]
        family_rep_metrics = evaluate_predictions(
            family_rep_predictions,
            query_records,
            train_records,
        )
        family_rep_metrics["seed"] = int(seed)
        family_prediction_frames.append(family_rep_metrics)

        family_rep_summary = summarize_metrics(family_rep_metrics)
        family_summary_frames.append(
            _summary_with_seed(
                family_rep_summary[
                    family_rep_summary["method"] == "family_representation"
                ],
                seed=int(seed),
            )
        )

        family_rep_control = summarize_family_control(family_rep_metrics)
        family_control_frames.append(
            _family_summary_with_seed(
                family_rep_control[
                    family_rep_control["method"] == "family_representation"
                ],
                seed=int(seed),
            )
        )

        family_rep_sanity = build_sanity_audit(
            family_rep_metrics,
            train_records,
            query_records,
        )
        family_sanity_frames.append(
            _sanity_with_seed(
                family_rep_sanity[
                    family_rep_sanity["method"] == "family_representation"
                ],
                seed=int(seed),
            )
        )

    if family_prediction_frames:
        prediction_detail = pd.concat(
            [prediction_detail, *family_prediction_frames], ignore_index=True
        )
    if family_summary_frames:
        seed_summary = pd.concat(
            [seed_summary, *family_summary_frames], ignore_index=True
        )
    if family_control_frames:
        family_control_report = pd.concat(
            [family_control_report, *family_control_frames], ignore_index=True
        )
    if family_sanity_frames:
        sanity_audit_report = pd.concat(
            [sanity_audit_report, *family_sanity_frames], ignore_index=True
        )
    stability_summary = aggregate_seed_summaries(seed_summary)
    comparison = compare_method_to_baseline(
        seed_summary,
        candidate_method="family_aware_prototype",
        baseline_method="constraint_aware",
    )
    representation_comparison = compare_method_to_baseline(
        seed_summary,
        candidate_method="family_representation",
        baseline_method="constraint_aware",
    )
    comparison = pd.concat([comparison, representation_comparison], ignore_index=True)

    output_dir.mkdir(parents=True, exist_ok=True)
    paths = {
        "prediction_detail": output_dir / "prediction_metrics_stage3.jsonl",
        "seed_summary": output_dir / "seed_summary_stage3.jsonl",
        "stability_summary": output_dir / "stability_summary_stage3.jsonl",
        "family_control": output_dir / "family_control_stage3.jsonl",
        "sanity_audit": output_dir / "sanity_audit_stage3.jsonl",
        "comparison": output_dir / "stage3_vs_stage2_comparison.jsonl",
    }

    prediction_detail.to_json(paths["prediction_detail"], orient="records", lines=True)
    seed_summary.to_json(paths["seed_summary"], orient="records", lines=True)
    stability_summary.to_json(paths["stability_summary"], orient="records", lines=True)
    family_control_report.to_json(paths["family_control"], orient="records", lines=True)
    sanity_audit_report.to_json(paths["sanity_audit"], orient="records", lines=True)
    comparison.to_json(paths["comparison"], orient="records", lines=True)
    return paths


def run_stage4_ablation(
    train_path: Path,
    query_path: Path,
    output_dir: Path,
    seeds: list[int],
    reranker_weights: RerankerWeights,
    use_branch: bool = True,
    use_motif: bool = True,
) -> dict[str, Path]:
    """Write Stage 4 ablation outputs for family and branch conditioning."""

    train_records = load_jsonl(train_path)
    query_records = load_jsonl(query_path)
    (
        prediction_detail,
        seed_summary,
        _,
        family_control_report,
        sanity_audit_report,
    ) = benchmark_methods_multi_seed(
        train_records,
        query_records,
        seeds=seeds,
        use_branch=use_branch,
        use_motif=use_motif,
        reranker_weights=reranker_weights,
    )

    ablation_configs = [
        FamilyRepresentationConfig(method_name="family_representation"),
        FamilyRepresentationConfig(
            method_name="family_representation_no_family",
            use_family_conditioning=False,
        ),
        FamilyRepresentationConfig(
            method_name="family_representation_no_branch",
            use_branch_conditioning=False,
        ),
        FamilyRepresentationConfig(
            method_name="family_representation_mass_query",
            mass_strategy="query_mass",
        ),
    ]
    baseline_comparison_methods = [
        "family_aware_prototype",
        "family_representation",
        "family_representation_no_family",
        "family_representation_no_branch",
        "family_representation_mass_query",
    ]

    stage4_prediction_frames: list[pd.DataFrame] = []
    stage4_summary_frames: list[pd.DataFrame] = []
    stage4_family_frames: list[pd.DataFrame] = []
    stage4_sanity_frames: list[pd.DataFrame] = []
    masked_prediction_frames: list[pd.DataFrame] = []
    masked_summary_frames: list[pd.DataFrame] = []

    for seed in seeds:
        family_aware_generator = FamilyAwarePrototypeGenerator(
            train_records,
            seed=int(seed),
        )
        family_aware_predictions = [
            family_aware_generator.generate_one(query)
            for _, query in query_records.iterrows()
        ]
        family_aware_metrics = evaluate_predictions(
            family_aware_predictions,
            query_records,
            train_records,
        )
        family_aware_metrics["seed"] = int(seed)
        stage4_prediction_frames.append(family_aware_metrics)

        family_aware_summary = summarize_metrics(family_aware_metrics)
        stage4_summary_frames.append(
            _summary_with_seed(
                family_aware_summary[
                    family_aware_summary["method"] == "family_aware_prototype"
                ],
                seed=int(seed),
            )
        )
        family_aware_control = summarize_family_control(family_aware_metrics)
        stage4_family_frames.append(
            _family_summary_with_seed(
                family_aware_control[
                    family_aware_control["method"] == "family_aware_prototype"
                ],
                seed=int(seed),
            )
        )
        family_aware_sanity = build_sanity_audit(
            family_aware_metrics,
            train_records,
            query_records,
        )
        stage4_sanity_frames.append(
            _sanity_with_seed(
                family_aware_sanity[
                    family_aware_sanity["method"] == "family_aware_prototype"
                ],
                seed=int(seed),
            )
        )

        for ablation_config in ablation_configs:
            generator = FamilyRepresentationGenerator(
                train_records,
                seed=int(seed),
                config=ablation_config,
            )
            predictions = [
                generator.generate_one(query) for _, query in query_records.iterrows()
            ]
            prediction_metrics = evaluate_predictions(
                predictions,
                query_records,
                train_records,
            )
            prediction_metrics["seed"] = int(seed)
            stage4_prediction_frames.append(prediction_metrics)

            summary = summarize_metrics(prediction_metrics)
            stage4_summary_frames.append(
                _summary_with_seed(
                    summary[summary["method"] == ablation_config.method_name],
                    seed=int(seed),
                )
            )

            family_control = summarize_family_control(prediction_metrics)
            stage4_family_frames.append(
                _family_summary_with_seed(
                    family_control[
                        family_control["method"] == ablation_config.method_name
                    ],
                    seed=int(seed),
                )
            )

            sanity_audit = build_sanity_audit(
                prediction_metrics,
                train_records,
                query_records,
            )
            stage4_sanity_frames.append(
                _sanity_with_seed(
                    sanity_audit[sanity_audit["method"] == ablation_config.method_name],
                    seed=int(seed),
                )
            )

        for mask_name in ["no_components", "no_branch", "no_family"]:
            masked_queries = mask_query_records(query_records, mask_name)
            masked_generator = FamilyRepresentationGenerator(
                train_records,
                seed=int(seed),
                config=FamilyRepresentationConfig(
                    method_name=f"family_representation_mask_{mask_name}"
                ),
            )
            masked_predictions = [
                masked_generator.generate_one(query)
                for _, query in masked_queries.iterrows()
            ]
            masked_metrics = evaluate_predictions(
                masked_predictions,
                query_records,
                train_records,
            )
            masked_metrics["seed"] = int(seed)
            masked_metrics["mask"] = mask_name
            masked_prediction_frames.append(masked_metrics)

            masked_summary = summarize_metrics(masked_metrics)
            masked_summary["mask"] = mask_name
            masked_summary_frames.append(_summary_with_seed(masked_summary, int(seed)))

    prediction_detail = pd.concat(
        [prediction_detail, *stage4_prediction_frames],
        ignore_index=True,
    )
    seed_summary = pd.concat(
        [seed_summary, *stage4_summary_frames],
        ignore_index=True,
    )
    family_control_report = pd.concat(
        [family_control_report, *stage4_family_frames],
        ignore_index=True,
    )
    sanity_audit_report = pd.concat(
        [sanity_audit_report, *stage4_sanity_frames],
        ignore_index=True,
    )
    stability_summary = aggregate_seed_summaries(seed_summary)
    masked_prediction_detail = (
        pd.concat(masked_prediction_frames, ignore_index=True)
        if masked_prediction_frames
        else pd.DataFrame()
    )
    masked_seed_summary = (
        pd.concat(masked_summary_frames, ignore_index=True)
        if masked_summary_frames
        else pd.DataFrame()
    )
    masked_stability_summary = aggregate_seed_summaries(masked_seed_summary)

    comparison_frames = [
        compare_method_to_baseline(
            seed_summary,
            candidate_method=method_name,
            baseline_method="constraint_aware",
        )
        for method_name in baseline_comparison_methods
    ]
    comparison = pd.concat(comparison_frames, ignore_index=True)

    ablation_reference = "family_representation"
    ablation_comparison_frames = [
        compare_method_to_baseline(
            seed_summary,
            candidate_method=method_name,
            baseline_method=ablation_reference,
        )
        for method_name in baseline_comparison_methods
        if method_name != ablation_reference
    ]
    ablation_comparison = pd.concat(ablation_comparison_frames, ignore_index=True)
    masked_methods = [
        "family_representation_mask_no_components",
        "family_representation_mask_no_branch",
        "family_representation_mask_no_family",
    ]
    masked_comparison_frames = [
        compare_method_to_baseline(
            pd.concat([seed_summary, masked_seed_summary], ignore_index=True),
            candidate_method=method_name,
            baseline_method="family_representation",
        )
        for method_name in masked_methods
    ]
    masked_comparison = pd.concat(masked_comparison_frames, ignore_index=True)

    output_dir.mkdir(parents=True, exist_ok=True)
    paths = {
        "prediction_detail": output_dir / "prediction_metrics_stage4.jsonl",
        "seed_summary": output_dir / "seed_summary_stage4.jsonl",
        "stability_summary": output_dir / "stability_summary_stage4.jsonl",
        "family_control": output_dir / "family_control_stage4.jsonl",
        "sanity_audit": output_dir / "sanity_audit_stage4.jsonl",
        "comparison": output_dir / "stage4_vs_stage2_comparison.jsonl",
        "ablation_comparison": output_dir / "stage4_ablation_comparison.jsonl",
        "masked_prediction_detail": output_dir
        / "masked_field_prediction_metrics_stage4.jsonl",
        "masked_seed_summary": output_dir / "masked_field_seed_summary_stage4.jsonl",
        "masked_stability_summary": output_dir
        / "masked_field_stability_summary_stage4.jsonl",
        "masked_comparison": output_dir / "masked_field_comparison_stage4.jsonl",
    }

    prediction_detail.to_json(paths["prediction_detail"], orient="records", lines=True)
    seed_summary.to_json(paths["seed_summary"], orient="records", lines=True)
    stability_summary.to_json(paths["stability_summary"], orient="records", lines=True)
    family_control_report.to_json(paths["family_control"], orient="records", lines=True)
    sanity_audit_report.to_json(paths["sanity_audit"], orient="records", lines=True)
    comparison.to_json(paths["comparison"], orient="records", lines=True)
    ablation_comparison.to_json(
        paths["ablation_comparison"], orient="records", lines=True
    )
    masked_prediction_detail.to_json(
        paths["masked_prediction_detail"], orient="records", lines=True
    )
    masked_seed_summary.to_json(
        paths["masked_seed_summary"], orient="records", lines=True
    )
    masked_stability_summary.to_json(
        paths["masked_stability_summary"], orient="records", lines=True
    )
    masked_comparison.to_json(paths["masked_comparison"], orient="records", lines=True)
    return paths


def load_jsonl(path: Path) -> pd.DataFrame:
    """Load a JSONL artifact into a DataFrame."""

    return pd.read_json(path, lines=True)


def mask_query_records(query_records: pd.DataFrame, mask_name: str) -> pd.DataFrame:
    """Hide one conditioning field while preserving query ids for evaluation."""

    masked = query_records.copy(deep=True)
    if mask_name == "no_components":
        masked["components"] = [{} for _ in range(len(masked))]
    elif mask_name == "no_branch":
        masked["branch_count"] = 0
    elif mask_name == "no_family":
        masked["family"] = "unknown"
    else:
        raise ValueError(
            "Unsupported mask_name "
            f"{mask_name!r}; expected no_components, no_branch, or no_family"
        )
    return masked


def run_benchmark(
    train_path: Path, query_path: Path, output_dir: Path
) -> tuple[Path, Path]:
    """Run the Stage 1 benchmark and write the standard artifact bundle."""

    train_records = load_jsonl(train_path)
    query_records = load_jsonl(query_path)
    prediction_metrics, summary, _, _ = benchmark_methods(train_records, query_records)
    output_dir.mkdir(parents=True, exist_ok=True)
    detail_path = output_dir / "prediction_metrics.jsonl"
    summary_path = output_dir / "summary_metrics.json"
    prediction_metrics.to_json(detail_path, orient="records", lines=True)
    summary_payload = summary.to_dict(orient="records")
    summary_path.write_text(json.dumps(summary_payload, indent=2), encoding="utf-8")
    return detail_path, summary_path
