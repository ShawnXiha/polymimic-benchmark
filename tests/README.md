# Tests Guide

## Purpose

The test suite is small and intentionally focused on the benchmark pipeline's most important contracts:

- dataset preparation produces the expected processed-record fields
- Stage 2 reranking behavior stays configurable
- Stage 3 generators improve family control without breaking output structure
- Stage 4 ablation variants change the intended conditioning signal

## Test file map

| File | What it protects |
|---|---|
| `test_prepare_dataset.py` | GlycoShape archive parsing and processed-record construction |
| `test_stage2_tuning.py` | Reranker weighting, multi-seed summaries, and best-config payload structure |
| `test_stage3_method.py` | Family-aware generation behavior and Stage 3 output artifacts |
| `test_stage4_ablation.py` | Ablation semantics for family, branch, and mass conditioning |

## Design notes

- Tests use tiny in-memory `pandas.DataFrame` fixtures instead of large dataset files.
- Most tests check behavioral contracts, not exact full-file snapshots.
- Synthetic examples are intentionally small so failures are easy to reason about.

## How to extend

When adding a new method or changing a schema:

1. Add the smallest fixture that exposes the changed behavior.
2. Assert on the contract that matters, not every derived field.
3. Prefer one focused test per stage-level behavior over one giant end-to-end test.

## Minimal run command

```bash
pytest tests
```

If `pytest` is unavailable in the active environment, at least run an AST or syntax pass plus the relevant script manually.
