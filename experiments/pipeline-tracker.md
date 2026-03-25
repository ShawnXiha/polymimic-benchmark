# Experiment Pipeline Tracker

## Project Info

- **Project**: Constraint-Aware Polysaccharide-Inspired Generation
- **Research Question**: Can a reproducible benchmark plus explicit structural constraints improve validity and target-family controllability for polysaccharide-inspired candidate generation relative to simpler baselines?
- **Start Date**: 2026-03-21
- **Source**: `/reset-roadmap.md`, `/planning/paper-story/paper-plan.md`, `/planning/experiments/experiment-plan.md`

## Pipeline Status

| Stage | Status | Attempts Used | Budget | Gate Met? |
|-------|--------|---------------|--------|-----------|
| 1. Initial Implementation | [ ] Not started / [ ] In progress / [x] Complete | 2 / 20 | ≤20 | [x] |
| 2. Hyperparameter Tuning | [ ] Not started / [ ] In progress / [x] Complete | 1 / 12 | ≤12 | [x] |
| 3. Proposed Method | [ ] Not started / [ ] In progress / [x] Complete | 2 / 12 | ≤12 | [x] |
| 4. Ablation Study | [ ] Not started / [ ] In progress / [x] Complete | 2 / 18 | ≤18 | [x] |

**Total Attempts**: 7 / 62

## Stage Details

### Stage 1: Initial Implementation
- **Baselines**: Rule-based sampler, retrieval/post-hoc-filtering baseline, string baseline, graph baseline
- **Target metric gate**: Baseline code runs end-to-end and produces stable dataset + metric outputs on prepared split
- **Best result**: Executable retrieval benchmark completed on prepared GlycoShape split; `constraint_aware` summary = validity `1.0`, constraint satisfaction `0.6047`, diversity `0.5714`
- **Status notes**: Stage 1 is complete as a runnable benchmark/resource baseline. Next work should target Stage 2 tuning (weights, seeds, sanity checks) and improved family-aware controllability.

### Stage 2: Hyperparameter Tuning
- **Key parameters**: generator length cap, sampling temperature, reranking weights, feature subset size
- **Best config**: `config_072` with reranker weights `{component_overlap=2.5, family_match=1.0, branch_similarity=0.5, motif_overlap=0.5, retrieval_score=0.1}` across seeds `7,13,29`
- **Stability gate**: Variance < 5% across 3 runs
- **Status notes**: Stage 2 is complete for stability. Tuned reranking is highly stable but still fails target-family control (`target_family=0.0`), so Stage 3 should change method capacity rather than keep tuning the same reranker family.

### Stage 3: Proposed Method
- **Method**: Constraint-aware generation with explicit structural control and evaluation-aware reranking
- **vs baseline gate**: Outperform tuned baseline on primary metric across 3 runs
- **Integration strategy**: add constraint modules incrementally on top of the first working baseline
- **Status notes**: Stage 3 is complete. Attempt 1 (prototype rewrite) failed; attempt 2 (`family_representation`) succeeded on the primary control metric with `constraint_satisfaction=0.8690` and `target_family=0.6978`, but secondary mass utility stayed weak (`0.0114`).

### Stage 4: Ablation Study
- **Components tested**: composition constraint, branching constraint, motif constraint, dual representation, utility-aware reranking
- **Key finding**: Removing family conditioning collapses the Stage 3 gain (`constraint_satisfaction=0.1841`, `target_family=0.0037`), and a follow-up branch-sensitive metric confirms branch control is real: `family_representation` keeps `branch_accuracy=1.0` while `no_branch` drops to `0.7253`.
- **Status notes**: Stage 4 is complete. The original branch null result was an evaluation blind spot, not evidence that branch conditioning was ineffective. `mass_query` remains diagnostic-only because it uses privileged query mass.

## Backtracking Log

| Date | From Stage | To Stage | Reason | Resolution |
|------|-----------|----------|--------|------------|
| | | | | |

## Cross-Stage Insights

- Stage 1 should treat family-aware splits and validator sanity as first-class deliverables, not cleanup work

## Results Summary

| Method | Primary Metric | Secondary Metric 1 | Secondary Metric 2 |
|--------|---------------|--------------------|--------------------|
| Published baseline | N/A | N/A | N/A |
| Reproduced baseline | Constraint satisfaction `0.6058` (`string_retrieval`) | Mass utility `0.5278` (`graph_retrieval`) | Diversity `0.8846` (`rule_based`) |
| Tuned baseline | Constraint satisfaction `0.6056 ± 0.0010` (`constraint_aware`, 3 seeds) | Mass utility `0.0946 ± 0.0028` | Target-family `0.0` (unresolved) |
| Proposed method | Constraint satisfaction `0.8690` (`family_representation`) | Target-family `0.6978` | Mass utility `0.0114` (tradeoff remains) |
| Stage 4 ablations | `no_family` drops constraint satisfaction to `0.1841` and target-family to `0.0037` | `no_branch` drops `branch_accuracy` from `1.0` to `0.7253` once measured | `mass_query` diagnostic reaches mass utility `1.0` |

## Evolution Memory Triggers

- [x] Pipeline succeeded → Trigger ESE (Experiment Strategy Evolution)
- [ ] No executable code within budget, or method underperforms baseline → Trigger IVE (Idea Validation Evolution)
- [ ] Evolution report written to `/memory/evolution-reports/`

## Handoff Checklist

- [x] All stage logs complete
- [x] Trajectory logs saved
- [x] Results tables ready for paper-writing
- [x] Ablation table ready
- [x] Key implementation details documented
- [x] evo-memory updated
