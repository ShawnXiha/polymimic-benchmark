# Project Guide

## Overview

For a code-first reading path, see `CODEBASE_GUIDE.md`.
For root-level asset triage, see `REPO_ASSET_GUIDE.md`.

This repository packages a narrow computational claim:

> **Constraint-aware generation and evaluation of polysaccharide-inspired candidates**

The project focuses on a reproducible pipeline rather than broad biological claims. The main moving parts are:

1. raw-source discovery and canonicalization
2. processed dataset creation
3. staged benchmark / tuning / method / ablation experiments
4. manuscript generation and supporting publication assets

## Repository map

| Path | Role |
|---|---|
| `README.md` | Top-level project overview and quick-start commands |
| `PROJECT_GUIDE.md` | Higher-level guide to the repo structure and workflow |
| `pyproject.toml` | Python package metadata and dependency definitions |
| `requirements.txt` | Exported pinned requirements including editable install |
| `src/polymimic/` | Python package for data, models, and evaluation |
| `scripts/` | CLI entry points for data prep, experiments, and paper builds |
| `data/` | Publisher-facing data package and processed dataset files |
| `results/` | Canonical outputs from the four experimental stages |
| `experiments/` | Execution tracking, stage trajectories, and experiment notes |
| `figures/` | Figure placeholder sources and caption notes |
| `paper.tex` / `supplementary.tex` | Generic manuscript and supplement |
| `iclr2026-paper.tex` | ICLR-specific manuscript variant |
| `aaai2026-paper.tex` | AAAI-specific manuscript variant |

## Python package structure

| Module path | Purpose |
|---|---|
| `src/polymimic/data/` | Data ingestion, canonicalization, feature extraction, path handling |
| `src/polymimic/eval/` | Benchmark orchestration, metric calculation, summary aggregation |
| `src/polymimic/models/` | Baselines, constraint-aware reranking, and family-aware generation logic |

## Typical workflow

### 1. Install environment

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

### 2. Build processed dataset

```bash
python3 scripts/prepare_dataset.py --source-dir /home/qiang/datasets/GlycoShape
```

### 3. Run experiments by stage

```bash
python3 scripts/run_benchmark.py
python3 scripts/run_stage2_tuning.py
python3 scripts/run_stage3_method.py
python3 scripts/run_stage4_ablation.py
```

### 4. Inspect results and experiment logs

- outputs: `results/`
- trajectory and execution context: `experiments/`
- publisher package: `data/`

### 5. Build manuscripts

```bash
./scripts/build_paper.sh
./scripts/build_iclr_paper.sh
```

AAAI build is optional and requires local AAAI style files in the repo root.

## Important file relationships

### Data flow

```text
/home/qiang/datasets/GlycoShape
  -> scripts/prepare_dataset.py
  -> data/processed/*.jsonl + dataset_metadata.json
  -> scripts/run_*.py
  -> results/stage*/
  -> paper.tex / supplementary.tex / iclr2026-paper.tex
```

### Provenance references

- experiment design: `planning/experiments/experiment-plan.md`
- execution summary: `experiments/pipeline-tracker.md`
- publisher-ready data package: `data/README.md`

## What each area is for

### `data/`

Contains publication-support data materials:

- processed dataset files
- raw-data provenance manifest
- bilingual documentation
- summary result metadata

### `experiments/`

Contains execution tracking rather than canonical result tables.

Use it to understand:

- which stages were run
- what changed between attempts
- trajectory notes and experiment memory

### `results/`

Contains canonical machine-readable outputs that back the reported claims. If you need the actual benchmark outputs, this is the main directory to inspect.

## Recommended reading order for new contributors

1. `README.md`
2. `PROJECT_GUIDE.md`
3. `data/README.md`
4. `scripts/README.md`
5. `src/polymimic/README.md`
6. `experiments/pipeline-tracker.md`
7. `results/README.md`
