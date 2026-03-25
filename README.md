# Polysaccharide-mimicry

Reset baseline for an AI-first polysaccharide-mimicry paper and reproducible repo.

## What this repo is now

This repository is being reset around a narrower and more defensible core:

> **Constraint-aware generation and evaluation of polysaccharide-inspired candidates**.

The central technical contribution is a **hierarchical-decoupling architecture** for structural mimicry. This method separates structural constraints (composition, branching) from semantic family features to improve the quality of generated polysaccharide-inspired structures.

### Hierarchical-Decoupling Architecture

The pipeline implements a multi-stage approach to structural mimicry:

1.  **Structural Base Selection (Stage 2):** Calibrates hard structural constraints (composition, branch count).
2.  **Hierarchical Refinement (Stage 3):** Introduces family-specific semantic features and motif-aware refinement.
3.  **Constraint Decoupling (Stage 4):** Ablates individual hierarchies to quantify their contribution.

See the [package guide](src/polymimic/README.md) for architectural details and the [scripts guide](scripts/README.md) for execution instructions.

## Source-of-truth planning doc

- `CODEBASE_GUIDE.md` - code-first map of the repository, data flow, and module ownership
- `REPO_ASSET_GUIDE.md` - root-level guide for active assets, archival notes, and generated files
- `ROOT_ARCHIVE_PLAN.md` - staged archive plan for historical planning documents at the repository root
- `REORG_STATUS.md` - current reorganization status, including what has already moved or been deleted

- [`reset-roadmap.md`](./reset-roadmap.md) — new master roadmap for repo, paper, experiments, and next actions

## Existing materials

Older ideation, planning, and experiment notes are kept in the repository as reference material.
They are **inputs**, not the current source of truth.

## Current repo reality

- Strong planning/history documents already exist
- Minimal runnable experiment assets currently exist under `experiments/stage1_baseline/`
- A production-grade ML/code pipeline has **not** yet been built

## Near-term build order

1. Define the minimal publishable claim
2. Build data + representation pipeline for polysaccharide-inspired structures
3. Implement reproducible baselines
4. Implement one bounded generation method
5. Generate figures/tables from scripts
6. Write the paper around regenerated artifacts

## Paper assets

This repo now contains multiple paper-oriented assets:

- `paper.tex` — main portable manuscript draft in generic `article` format
- `supplementary.tex` — supplementary material draft
- `aaai2026-paper.tex` — AAAI-oriented variant (requires local AAAI style files in repo root)
- `iclr2026-paper.tex` — ICLR-oriented variant using external style files from:
  - `/home/qiang/project/foodsci/polysaccharides/PolysaccharideDeNovo/paper_draft/submission/iclr/iclr2026_conference.sty`
  - `/home/qiang/project/foodsci/polysaccharides/PolysaccharideDeNovo/paper_draft/submission/iclr/iclr2026_conference.bst`
- `references.bib` — BibTeX bibliography used by all manuscript variants

## Code and project layout

The repository is organized around a small reproducible Python package plus experiment and paper assets:

- `src/polymimic/` — Python package implementing data loading, feature extraction, evaluation, and generation methods
- `scripts/` — command-line entry points for dataset preparation, experiment stages, and paper builds
- `data/` — publisher-facing data package plus processed dataset files used by the experiments
- `results/` — canonical experiment outputs grouped by stage
- `experiments/` — execution logs, trajectory records, and experiment tracking documents
- `figures/` — placeholder and manuscript-support figure sources
- `paper.tex`, `supplementary.tex`, `iclr2026-paper.tex`, `aaai2026-paper.tex` — manuscript variants

More detailed project/file guidance is available in:

- `PROJECT_GUIDE.md`
- `scripts/README.md`
- `src/polymimic/README.md`
- `experiments/README.md`
- `results/README.md`

## Environment setup

### Install the package in editable mode

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

This installs the local package (`-e .`) and the pinned dependencies exported from `pyproject.toml`.

### Development tooling

The project metadata lives in `pyproject.toml`.

- Runtime package name: `polymimic`
- Python requirement: `>=3.11`
- Main dependencies: `numpy`, `pandas`, `scikit-learn`, `networkx`, `pyyaml`
- Dev tools: `pytest`, `ruff`, `pyright`

Typical checks:

```bash
ruff check .
pyright
pytest
```

## Running the code pipeline

### 1. Prepare the dataset

```bash
python3 scripts/prepare_dataset.py --source-dir /home/qiang/datasets/GlycoShape
```

This writes the canonical processed dataset into `data/processed/`:

- `records.jsonl`
- `train.jsonl`
- `validation.jsonl`
- `test.jsonl`
- `dataset_metadata.json`

### 2. Run Stage 1 baseline benchmark

```bash
python3 scripts/run_benchmark.py
```

Outputs are written to `results/stage1_baseline/`.

### 3. Run Stage 2 tuning

```bash
python3 scripts/run_stage2_tuning.py
```

Outputs are written to `results/stage2_tuning/`.

### 4. Run Stage 3 proposed method

```bash
python3 scripts/run_stage3_method.py
```

Outputs are written to `results/stage3_method/`.

### 5. Run Stage 4 ablation study

```bash
python3 scripts/run_stage4_ablation.py
```

Outputs are written to `results/stage4_ablation/`.

## Figure placeholders

Placeholder figure assets live under `figures/`:

- `figures/method-overview-placeholder.tex`
- `figures/teaser-placeholder.tex`
- `figures/failure-case-placeholder.tex`
- `figures/FIGURE_CAPTIONS.md`

### File sources

- The placeholder figure `.tex` files were created in this repo from the validated experiment/story artifacts (`planning/paper-story/paper-plan.md`, `planning/experiments/figure-sketches.md`, `experiments/pipeline-tracker.md`, `memory/experiment-memory.md`).
- `references.bib` was generated from external literature lookup and then used as the source of truth for manuscript citations.
- `iclr2026-paper.tex` uses the external ICLR venue files listed above via the build script, rather than copying them into this repo.

## How to use

### Build the portable main paper and supplement

```bash
./scripts/build_paper.sh
```

This builds:

- `paper.pdf`
- `supplementary.pdf`

### Build the ICLR variant

```bash
./scripts/build_iclr_paper.sh
```

This script uses the external style files from:

- `/home/qiang/project/foodsci/polysaccharides/PolysaccharideDeNovo/paper_draft/submission/iclr/iclr2026_conference.sty`
- `/home/qiang/project/foodsci/polysaccharides/PolysaccharideDeNovo/paper_draft/submission/iclr/iclr2026_conference.bst`

and produces:

- `iclr2026-paper.pdf`

### Build placeholder figures

```bash
cd figures
latexmk -pdf method-overview-placeholder.tex
latexmk -pdf teaser-placeholder.tex
latexmk -pdf failure-case-placeholder.tex
```

This produces placeholder PDFs that can be swapped into the manuscript later.

## Data package for publishers

The repository now includes a publisher-facing data package under `data/`.

It contains:

- bilingual documentation for raw data, processed data, methods, and results
- processed dataset files used by the experiments
- raw data provenance and source inventory
- analysis method summaries and evaluation protocols
- result summaries for publication support

See `data/README.md` for details.
