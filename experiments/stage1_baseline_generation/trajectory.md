# Stage Log: Stage 1 — Initial Implementation

## Stage Info

- **Pipeline**: Constraint-Aware Polysaccharide-Inspired Generation
- **Stage**: 1 — Initial Implementation
- **Budget**: 20 attempts
- **Gate Condition**: At least one prepared dataset and one executable baseline run produce stable metric outputs
- **Start Date**: 2026-03-21

## Attempt Log

| # | Hypothesis | Code Changes | Configuration | Result | Analysis | Gate Met? |
|---|-----------|-------------|--------------|--------|----------|-----------|
| 1 | A generic data-preparation scaffold can be implemented before dataset-specific details are finalized. | Added `pyproject.toml`, `src/polymimic/data/*`, `scripts/prepare_dataset.py`, and experiment tracker reset files. | Default local paths (`/home/qiang/datasets/GlycoShape`, `/home/qiang/project/foodsci/polysaccharides/glycowork`) | Scaffold created; execution pending final dataset inspection. | Hypothesis partially confirmed. We can move quickly once the dataset schema is verified. | [ ] |
| 2 | A retrieval-first benchmark plus constraint-aware reranking can run end-to-end on the prepared GlycoShape split and emit reusable Stage 1 metrics. | Fixed package-relative imports in `src/polymimic/{data,models,eval}`, hardened DataFrame row access helpers, made glycowork fallback safe, and stabilized summary metric serialization. | `python3 scripts/run_benchmark.py`; outputs in `results/stage1_baseline/`; processed split from `data/processed/*.jsonl` | Success. `prediction_metrics.jsonl` and `summary_metrics.json` regenerated; `constraint_aware` reached `constraint_satisfaction=0.6047`, `validity=1.0`, `diversity=0.5714`. | Stage 1 gate is met for executable baseline evidence. Retrieval-based methods dominate rule-based constraint satisfaction; target-family is still 0.0 for all methods, so family controllability remains an open Stage 2/3 issue. | [x] |
| 3 | A uv-managed local environment can make the repo reproducibly runnable without relying on ad hoc global Python tooling. | Added `[dependency-groups].dev` to `pyproject.toml`, generated `uv.lock` and `requirements.txt`, removed script-level `sys.path` bootstrapping, and cleaned test imports. | `uv lock`; `uv sync --dev`; `uv export --format requirements.txt --output-file requirements.txt`; `uv run pytest`; `uv run ruff check .`; `uv run pyright`; `uv run python scripts/prepare_dataset.py --source-dir /home/qiang/datasets/GlycoShape`; `uv run python scripts/run_benchmark.py` | Success. `.venv` created, project installed editable, all verification commands passed in the managed environment. | This resolves the earlier environment limitation. The repo is now runnable through uv with reproducible dependency metadata and no manual `PYTHONPATH` hack. | [x] |

## Gate Assessment

- **Gate condition**: Baseline code must run end-to-end on a prepared split
- **Current best result**: `scripts/run_benchmark.py` executes successfully on prepared GlycoShape-derived train/validation splits and writes `results/stage1_baseline/prediction_metrics.jsonl` plus `results/stage1_baseline/summary_metrics.json`
- **Met?**: [x] Yes / [ ] No
- **If not met**: [ ] Continue (attempts remaining) / [ ] Load experiment-craft / [ ] Escalate to evo-memory

## Key Observations

- Existing repo planning is strong enough to support immediate implementation once data schema is known.
- Local glycowork integration can be made optional via path-based import fallback.
- The current benchmark is a validated retrieval-plus-rerank loop, not a de novo generator yet.
- `constraint_aware` improves over `rule_based` on constraint satisfaction, but not over `string_retrieval`, so Stage 2 should focus on stronger utility signals and family-aware controls.
- The uv-managed environment removes the prior local-tooling gap: `pytest`, `ruff`, and `pyright` now run successfully via `uv run`.

## Lessons Learned

- [Reusable] Building experiment logging before model code reduces drift between implementation and paper claims.
- [Reusable] Family-aware split logic should live in Stage 1, not be postponed to evaluation cleanup.
- [Reusable] Relative package imports matter early; they prevent avoidable breakage once the code is exercised outside a single script entrypoint.
- [Reusable] For pandas-heavy prototypes, typed row access helpers reduce diagnostics noise without slowing iteration.
- [Reusable] Once editable installation is in place, remove manual `sys.path` bootstrapping from scripts so lint and runtime behavior agree.

## Next Stage Preparation

- [x] Gate condition verified
- [x] Results documented and saved to `/experiments/stage1_baseline_generation/`
- [x] Trajectory log completed
- [x] Key artifacts ready for next stage
