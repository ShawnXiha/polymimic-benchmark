# Scripts Guide

This directory contains the command-line entry points for data preparation, experiments, and manuscript builds.

For a repo-wide code map and schema contract, see `CODEBASE_GUIDE.md`.

## Experiment scripts

| Script | Purpose | Default inputs | Default outputs |
|---|---|---|---|
| `prepare_dataset.py` | Build canonical processed dataset from raw GlycoShape archives or tabular sources | `/home/qiang/datasets/GlycoShape` | `data/processed/` |
| `run_benchmark.py` | Run Stage 1 baseline benchmark | `data/processed/train.jsonl`, `data/processed/validation.jsonl` | `results/stage1_baseline/` |
| `run_stage2_tuning.py` | Run Stage 2 reranker tuning across seeds and weight grids | train + validation splits | `results/stage2_tuning/` |
| `run_stage3_method.py` | Run Stage 3 hierarchical-decoupling method using Stage 2 best config | train + validation splits + `results/stage2_tuning/best_config.json` | `results/stage3_method/` |
| `run_stage4_ablation.py` | Run Stage 4 ablation of decoupling components | train + validation splits + `results/stage2_tuning/best_config.json` | `results/stage4_ablation/` |

## Hierarchical-Decoupling Execution

The core experiment workflow for the hierarchical-decoupling method spans Stages 2, 3, and 4:

1.  **Stage 2 (Tuning):** Calibrate structural constraints.
    ```bash
    python3 scripts/run_stage2_tuning.py --seeds 7,13,29
    ```
2.  **Stage 3 (Full Method):** Execute the proposed hierarchical-decoupling generator.
    ```bash
    python3 scripts/run_stage3_method.py --seeds 7,13,29
    ```
3.  **Stage 4 (Ablation):** Quantify the contribution of decoupled constraints.
    ```bash
    python3 scripts/run_stage4_ablation.py --seeds 7,13,29
    ```

## Paper build scripts

| Script | Purpose | Notes |
|---|---|---|
| `build_paper.sh` | Build `paper.tex` and `supplementary.tex` | Also prebuilds placeholder figure PDFs |
| `build_iclr_paper.sh` | Build `iclr2026-paper.tex` | Requires external ICLR `.sty` and `.bst` files |
| `build_aaai_paper.sh` | Build `aaai2026-paper.tex` | Requires `aaai2026.sty` and `aaai2026.bst` in repo root |

## Common commands

### Prepare dataset

```bash
python3 scripts/prepare_dataset.py --source-dir /home/qiang/datasets/GlycoShape
```

### Stage 1

```bash
python3 scripts/run_benchmark.py
```

### Stage 2

```bash
python3 scripts/run_stage2_tuning.py --seeds 7,13,29
```

### Stage 3

```bash
python3 scripts/run_stage3_method.py --seeds 7,13,29
```

### Stage 4

```bash
python3 scripts/run_stage4_ablation.py --seeds 7,13,29
```

## Notes

- The experiment scripts default to the processed train/validation splits already stored in `data/processed/`.
- Stage 3 and Stage 4 depend on the Stage 2 best configuration file.
- The paper build scripts regenerate placeholder figures before compiling manuscripts when applicable.
