# Results Guide

This directory contains the canonical experiment outputs grouped by stage.

## Stage directories

| Path | Role |
|---|---|
| `stage1_baseline/` | Baseline benchmark metrics and summaries |
| `stage2_tuning/` | Base selection tuning (structural weights) |
| `stage3_method/` | Hierarchical-decoupling method results and comparisons |
| `stage4_ablation/` | Ablation of decoupling hierarchies |

## Hierarchical-Decoupling Artifacts

Key performance and ablation artifacts are located in the following directories:

-   `results/stage3_method/`:
    -   `stage3_vs_stage2_comparison.jsonl`: Primary performance improvement over structural baselines.
    -   `family_control*.jsonl`: Verification of family-specific constraint preservation.
-   `results/stage4_ablation/`:
    -   `stage4_ablation_comparison.jsonl`: Quantitative contribution of decoupled constraint layers.

## Typical file types

| File pattern | Meaning |
|---|---|
| `prediction_metrics*.jsonl` | Detailed per-query prediction metrics |
| `summary_metrics.json` | Aggregated baseline metrics |
| `best_config.json` | Selected tuned configuration |
| `stability_summary*.jsonl` | Multi-seed aggregated metrics |
| `seed_summary*.jsonl` | Per-seed summaries |
| `family_control*.jsonl` | Family-specific control summaries |
| `sanity_audit*.jsonl` | Validation / sanity-check outputs |
| `*_comparison.jsonl` | Direct comparison between methods or stages |

## Reading order

If you want a quick understanding of the result progression:

1. `stage1_baseline/summary_metrics.json`
2. `stage2_tuning/best_config.json`
3. `stage3_method/stage3_vs_stage2_comparison.jsonl`
4. `stage4_ablation/stage4_ablation_comparison.jsonl`

For publisher-facing summaries, also see:

- `data/results/stage_summary.json`
- `data/results/file_index.json`
