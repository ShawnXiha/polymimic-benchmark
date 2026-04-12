# polymimic-benchmark

Reproducible benchmark and reference implementation for constraint-aware generation of polysaccharide-inspired candidates.

Repository: <https://github.com/ShawnXiha/polymimic-benchmark>

## Overview

This project accompanies the manuscript:

**Hierarchical Decoupling for Constraint-Aware Polysaccharide-Inspired Candidate Generation**

The repository is organized around a narrow and defensible scope:

- benchmarked computational generation
- structural/statistical mimicry rather than biological efficacy
- reproducible Stage 1-4 experiment artifacts
- explicit evaluation of controllability, novelty, diversity, and bounded utility

The core method is a hierarchical-decoupling generator that separates composition-oriented assignment from topology assembly. The benchmark and artifact package are designed so manuscript claims can be traced back to concrete scripts and result files.

## What Is In The Repo

- [`src/polymimic/`](src/polymimic/README.md): Python package for data handling, baselines, method logic, and evaluation
- [`scripts/`](scripts/README.md): command-line entry points for dataset preparation and Stage 1-4 runs
- [`data/`](data/README.md): processed benchmark data, methods notes, and publisher-facing data-package materials
- [`results/`](results/README.md): canonical outputs for Stage 1 baseline, Stage 2 tuning, Stage 3 method comparison, and Stage 4 ablation
- [`experiments/`](experiments/README.md): experiment tracking and execution records
- [`paper.tex`](paper.tex): main manuscript draft
- [`supplementary.tex`](supplementary.tex): supplementary material draft

High-level repository maps:

- [`PROJECT_GUIDE.md`](PROJECT_GUIDE.md)
- [`CODEBASE_GUIDE.md`](CODEBASE_GUIDE.md)
- [`REPO_ASSET_GUIDE.md`](REPO_ASSET_GUIDE.md)

## Benchmark Framing

The benchmark evaluates **conditional generation of new polysaccharide-inspired candidates** from structured query cues. Fair generator variants condition on fields such as:

- family label
- composition-derived components
- branch count
- length
- motif annotations

The task is to generate a new candidate that satisfies these cues without simply replaying the query record.

Main reported metrics include:

- validity
- constraint satisfaction
- target-family controllability
- novelty
- diversity
- mass utility
- branch accuracy

`mass utility` is treated as a bounded secondary utility-oriented evaluation metric. Query-side mass is not a fair inference-time conditioning signal for the main method; the mass-query variant is retained only as a privileged diagnostic ceiling. The current paper's strongest claims are about controllability and reproducibility, not downstream biological function.

## Quick Start

### Environment

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

Project metadata is defined in [`pyproject.toml`](pyproject.toml). The runtime package name is `polymimic`.

### Prepare Data

```bash
python scripts/prepare_dataset.py --source-dir /path/to/GlycoShape
```

This writes the canonical processed dataset into `data/processed/`.

### Run The Benchmark Stages

```bash
python scripts/run_benchmark.py
python scripts/run_stage2_tuning.py
python scripts/run_stage3_method.py
python scripts/run_stage4_ablation.py
```

Outputs are written under `results/stage1_baseline/`, `results/stage2_tuning/`, `results/stage3_method/`, and `results/stage4_ablation/`.

### Developer Checks

```bash
ruff check .
pyright
pytest
```

## Key Artifacts

Representative benchmark summaries live in:

- [`data/results/stage_summary.json`](data/results/stage_summary.json)
- [`results/stage3_method/stage3_vs_stage2_comparison.jsonl`](results/stage3_method/stage3_vs_stage2_comparison.jsonl)
- [`results/stage4_ablation/stage4_ablation_comparison.jsonl`](results/stage4_ablation/stage4_ablation_comparison.jsonl)
- [`results/stage4_ablation/masked_field_comparison_stage4.jsonl`](results/stage4_ablation/masked_field_comparison_stage4.jsonl)
- [`results/stage4_ablation/ood_fewshot_summary.json`](results/stage4_ablation/ood_fewshot_summary.json)
- [`results/stage4_ablation/sanity_audit_stage4.jsonl`](results/stage4_ablation/sanity_audit_stage4.jsonl)

## Manuscript Assets

Main paper assets:

- [`paper.tex`](paper.tex)
- [`supplementary.tex`](supplementary.tex)
- [`references.bib`](references.bib)

Public-facing presentation assets:

- [`presentations/polymimic_public_talk_zh.pptx`](presentations/polymimic_public_talk_zh.pptx): Chinese slide deck for a broad, non-specialist academic audience
- [`presentations/polymimic_public_talk_script_zh.md`](presentations/polymimic_public_talk_script_zh.md): slide-by-slide Chinese speaking script
- [`presentations/generate_public_talk_zh.py`](presentations/generate_public_talk_zh.py): reproducible generator for the Chinese public-talk deck

Submission-oriented wrappers are also included for several venue targets:

- [`Bioinformatics-Advances/`](Bioinformatics-Advances)
- [`BMC-Bioinformatics/`](BMC-Bioinformatics)
- [`Journal-of-Cheminformatics/`](Journal-of-Cheminformatics)

## Reproducibility Notes

The repository preserves:

- script-generated splits and result summaries
- Stage 1-4 experiment outputs
- audit artifacts for duplication, self-retrieval, and branch sensitivity
- manuscript and supplementary sources aligned to released JSON/JSONL artifacts

This is intended to function both as a method repository and as a compact benchmark/resource package for future polysaccharide-generation work.

## Citation

If you use this repository, please cite the accompanying manuscript:

```bibtex
@misc{polymimic_benchmark_2026,
  title        = {Hierarchical Decoupling for Constraint-Aware Polysaccharide-Inspired Candidate Generation},
  author       = {Anonymous Authors},
  year         = {2026},
  howpublished = {\url{https://github.com/ShawnXiha/polymimic-benchmark}}
}
```
