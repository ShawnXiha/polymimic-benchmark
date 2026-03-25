# Stage Log: Stage 2 — Hyperparameter Tuning

## Stage Info

- **Pipeline**: Constraint-Aware Polysaccharide-Inspired Generation
- **Stage**: 2 — Hyperparameter Tuning
- **Budget**: 12 attempts
- **Gate Condition**: Stable best configuration with variance < 5% across 3 runs
- **Start Date**: 2026-03-21

## Attempt Log

| # | Hypothesis | Code Changes | Configuration | Result | Analysis | Gate Met? |
|---|-----------|-------------|--------------|--------|----------|-----------|
| 1 | Pending Stage 1 completion | N/A | N/A | N/A | N/A | [ ] |
| 2 | Multi-seed reranker tuning can identify a stable weight configuration while exposing whether family-aware control is actually improving. | Added configurable `RerankerWeights`, multi-seed benchmark support, family-control summaries, sanity-audit generation, `scripts/run_stage2_tuning.py`, and `tests/test_stage2_tuning.py`. | `uv run python scripts/run_stage2_tuning.py` with seeds `7,13,29`; weight grid over component/family/branch/motif/retrieval coefficients; branch/motif enabled. | Success. Best config `config_072` used weights `{component=2.5, family=1.0, branch=0.5, motif=0.5, retrieval=0.1}` with objective `0.3201`. `constraint_aware` achieved `constraint_satisfaction=0.6056 ± 0.0010`, `mass_utility=0.0946 ± 0.0028`, `diversity=0.5733 ± 0.0026`. | Stage 2 gate is met for stability: all tuned metrics showed variance far below the 5% threshold across 3 seeds. However, family control remains unresolved: `target_family=0.0` and sanity audit `family_target_rate=0.0`, so Stage 3 must add stronger family-aware generation/control instead of relying on reranking weight changes alone. | [x] |

## Gate Assessment

- **Gate condition**: Stable tuned configuration across seeds
- **Current best result**: `results/stage2_tuning/best_config.json` with stable 3-seed tuned reranker and full Stage 2 artifacts (`sweep_results.json`, `seed_summary_best.jsonl`, `stability_summary_best.jsonl`, `family_control_best.jsonl`, `sanity_audit_best.jsonl`)
- **Met?**: [x] Yes / [ ] No
- **If not met**: [ ] Continue (attempts remaining) / [ ] Load experiment-craft / [ ] Escalate to evo-memory

## Key Observations

- Stage 2 begins only after Stage 1 produces an executable baseline.
- Weight tuning alone improves stability but does not fix the family-control failure mode.
- The best reranker setting downweights branch, motif, and retrieval score while emphasizing component overlap, suggesting current performance is dominated by coarse compositional similarity.
- Sanity audits show `self_retrieval_rate=0.0`, so results are not driven by exact query replay, but `novelty=0.0` and high mass error remain weak points.

## Lessons Learned

- [Reusable] Multi-seed aggregation should be a first-class benchmark path, not an afterthought bolted onto single-run summaries.
- [Reusable] Family-aware reporting is necessary even when family-aware control is failing; otherwise a major negative result stays hidden behind aggregate metrics.
- [Reusable] If family-match remains 0.0 after weight sweeps, move effort into candidate generation/control design rather than continuing to tune reranker coefficients.

## Next Stage Preparation

- [x] Gate condition verified
- [x] Results documented and saved to `/experiments/stage2_tuning_generation/`
- [x] Trajectory log completed
- [x] Key artifacts ready for next stage
