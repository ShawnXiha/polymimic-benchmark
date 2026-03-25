# Codebase Guide

## Purpose

This document explains the repository as code, not as a paper project. If you want to understand where data enters, how methods are evaluated, and which files own which responsibilities, start here.

## Execution flow

The runtime path is:

```text
raw GlycoShape archives or generic glycan tables
  -> scripts/prepare_dataset.py
  -> data/processed/{records,train,validation,test}.jsonl
  -> scripts/run_benchmark.py
  -> scripts/run_stage2_tuning.py
  -> scripts/run_stage3_method.py
  -> scripts/run_stage4_ablation.py
  -> results/stage*/
```

The package behind that flow is intentionally small:

- `polymimic.data` builds a normalized record table.
- `polymimic.models` defines retrieval baselines, reranking, and synthetic generators.
- `polymimic.eval` computes metrics and writes benchmark artifacts.

## Recommended reading order

1. `scripts/prepare_dataset.py`
2. `src/polymimic/data/glycoshape.py`
3. `src/polymimic/data/constraints.py`
4. `src/polymimic/models/common.py`
5. `src/polymimic/models/baselines.py`
6. `src/polymimic/models/constraint_method.py`
7. `src/polymimic/eval/metrics.py`
8. `src/polymimic/eval/benchmark.py`

This order follows execution order instead of directory order.

For root-level asset triage, see `REPO_ASSET_GUIDE.md`.

## Processed-record schema

Most of the repo assumes a processed record contains these fields:

| Column | Meaning |
|---|---|
| `record_id` | Stable identifier for the row |
| `source_path` | Raw-source provenance |
| `raw_glycan` | Original string read from the source |
| `canonical_glycan` | Canonicalized glycan-like string |
| `family` | Family label used for control |
| `components` | Token-count dictionary used by overlap metrics and generators |
| `tokens` | Tokenized canonical string |
| `composition` | Derived composition dictionary |
| `branch_count` | Bracket-count topology proxy |
| `length` | Token-length proxy |
| `mass` | Utility-related numeric feature |
| `entropy` | Optional archive metadata |
| `cluster_count` | Optional archive metadata |
| `motifs` | Optional motif list used by reranking |

The important maintenance rule is that this schema should stay stable even when the source adapter is not GlycoShape. If a field is unavailable, the ingestion code should materialize an explicit default rather than dropping the column.

## Directory ownership

### `src/polymimic/data/`

Owns ingestion and feature derivation.

- `glycoshape.py`: archive parsing and canonical record construction
- `constraints.py`: tokenization plus family, composition, and branch inference
- `discovery.py`: generic tabular source discovery
- `paths.py`: repo-relative path helpers
- `schema.py`: lightweight structured containers

### `src/polymimic/models/`

Owns prediction-time logic.

- `common.py`: shared row-access helpers and `CandidateResult`
- `baselines.py`: rule-based, string-retrieval, and graph-retrieval baselines
- `constraint_method.py`: reranker plus family-aware generation variants

### `src/polymimic/eval/`

Owns metrics and orchestration.

- `metrics.py`: validity, overlap, family control, utility, diversity, sanity audits
- `benchmark.py`: multi-seed execution, aggregation, and stage-specific artifact writing

### `scripts/`

Owns CLI entry points only. If business logic grows large, move it into `src/polymimic/` and keep the script thin.

## Experiment stage mapping

| Stage | Main code path | Main output directory |
|---|---|---|
| Stage 1 baseline | `scripts/run_benchmark.py` -> `polymimic.eval.benchmark.run_benchmark` | `results/stage1_baseline/` |
| Stage 2 tuning | `scripts/run_stage2_tuning.py` | `results/stage2_tuning/` |
| Stage 3 method | `scripts/run_stage3_method.py` -> `run_stage3_method` | `results/stage3_method/` |
| Stage 4 ablation | `scripts/run_stage4_ablation.py` -> `run_stage4_ablation` | `results/stage4_ablation/` |

## Editing guidelines

### If you change ingestion

Update:

- `scripts/prepare_dataset.py`
- `src/polymimic/data/glycoshape.py`
- any affected tests in `tests/test_prepare_dataset.py`

Then re-run:

```bash
python -m compileall src scripts tests
pytest tests/test_prepare_dataset.py
```

### If you add a method

Update:

- `src/polymimic/models/`
- `src/polymimic/eval/benchmark.py`
- the relevant stage script under `scripts/`
- the matching tests

### If you change a metric

Update:

- `src/polymimic/eval/metrics.py`
- any benchmark summaries or comparisons that consume it
- manuscript tables or captions if the metric is reported there

## Current architectural reality

This is a benchmark-oriented heuristic codebase, not a training framework. That matters for maintenance:

- there is no trainer abstraction to preserve
- most behavior is traceable from one function call stack
- comments should explain assumptions and data contracts, not framework ceremony

## Minimal verification loop

Use this when making structural code changes:

```bash
python -m compileall src scripts tests
pytest
```

If `pytest` is not available in the active environment, `compileall` is still worth running because it validates imports and syntax across the repo.
