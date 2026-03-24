# Analysis Results Documentation (English)

## Purpose

This folder provides publisher-facing summaries of the experiment outputs associated with the polysaccharide-inspired generation benchmark.

These result summaries serve as the **canonical source for all publication tables and plots**. The JSON files provided here (e.g., `stage_summary.json`) contain the exact metric values reported in the main manuscript and supplementary materials.

## Canonical result locations in the repository

The full machine-generated outputs remain in the repository under:

- `results/stage1_baseline/`
- `results/stage2_tuning/`
- `results/stage3_method/`
- `results/stage4_ablation/`

This package stores compact summaries and a file index for publication support.

## Included files

- `stage_summary.json` — compact summary of the main findings across stages
- `file_index.json` — index of canonical result files and their role

## Main findings summarized

- Stage 1 established a runnable benchmark/resource baseline.
- Stage 2 improved reranking stability but did not solve target-family control.
- Stage 3 `family_representation` improved constraint satisfaction and target-family control versus the tuned baseline.
- Stage 4 showed that removing family conditioning collapses the main gain, and branch-sensitive evaluation confirms branch information matters.
