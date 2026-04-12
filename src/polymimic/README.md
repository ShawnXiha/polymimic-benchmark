# `polymimic` Package Guide

This package contains the Python implementation for the reproducible polysaccharide-inspired generation pipeline.

For repository-level execution flow and file ownership, pair this guide with `CODEBASE_GUIDE.md`.

## Subpackages

| Path | Role |
|---|---|
| `data/` | Raw-data discovery, GlycoShape parsing, canonicalization helpers, feature extraction, path management |
| `eval/` | Benchmark execution, metric calculation, seed aggregation, and comparison summaries |
| `models/` | Baselines, reranking, and family-aware generation methods |

## `data/` module

| File | Purpose |
|---|---|
| `paths.py` | Defines repo-relative data paths and external default source paths |
| `glycoshape.py` | Loads GlycoShape zip archives and extracts normalized record fields |
| `glycowork_loader.py` | Loads a local glycowork canonicalizer/tokenizer if available |
| `constraints.py` | Infers family, composition, branch count, and token-level structure features |
| `discovery.py` | Discovers raw tabular input sources and glycan-containing columns |
| `schema.py` | Data schema helpers for processed records |

## `eval/` module

| File | Purpose |
|---|---|
| `metrics.py` | Defines evaluation metrics and summary helpers |
| `benchmark.py` | Runs multi-method, multi-seed benchmarks and writes aggregated outputs |

## `models/` module

| File | Purpose |
|---|---|
| `baselines.py` | Baseline retrieval and rule-based methods |
| `constraint_method.py` | Core hierarchical-decoupling implementation (constraint-aware reranker and family-aware generation) |
| `common.py` | Shared result/data helpers across model implementations |

## Hierarchical-Decoupling Architecture

The proposed method implements a **hierarchical-decoupling architecture** for polysaccharide-inspired generation. In the released code this is a transparent heuristic generator, not a trained composition-prediction model. The approach separates composition-conditioned assignment from topology rendering:

1.  **Stage 1-2 (Base Selection):** Candidate retrieval and reranking using structural constraints (composition, branch count).
2.  **Stage 3 (Family Representation):** Heuristic assignment of family/component tokens followed by branch-aware rendering.
3.  **Stage 4 (Ablation):** Component-level decoupling to evaluate the impact of family, branch, and privileged-mass signals.

The core logic resides in `src/polymimic/models/constraint_method.py`.

## Key concepts

- **Processed records** are stored as JSONL rows with canonical glycans and derived structural features.
- **Constraint-aware reranking** uses weighted overlap and family/branch/motif signals.
- **Stage 3** introduces family-aware heuristic generation methods.
- **Stage 4** removes components or changes settings to quantify their contribution.
