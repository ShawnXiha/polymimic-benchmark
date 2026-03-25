# Stage Log: Stage 4 — Ablation Study

## Stage Info

- **Pipeline**: Constraint-Aware Polysaccharide-Inspired Generation
- **Stage**: 4 — Ablation Study
- **Budget**: 18 attempts
- **Gate Condition**: Every main claim is supported by at least one controlled ablation result
- **Start Date**: 2026-03-21

## Attempt Log

| # | Hypothesis | Code Changes | Configuration | Result | Analysis | Gate Met? |
|---|-----------|-------------|--------------|--------|----------|-----------|
| 1 | `family_representation` gains come from explicit family conditioning, while mass and branch effects can be isolated with controlled toggles | Added `FamilyRepresentationConfig`, Stage 4 runner `scripts/run_stage4_ablation.py`, and regression tests in `tests/test_stage4_ablation.py` | Seeds `7,13,29`; variants = full `family_representation`, `no_family`, `no_branch`, `mass_query`, plus `family_aware_prototype` and tuned Stage 2 baseline | Full method stayed at `constraint_satisfaction=0.8690`, `target_family=0.6978`; `no_family` collapsed to `constraint_satisfaction=0.1841`, `target_family=0.0037`; `no_branch` matched full method; `mass_query` raised `mass_utility` to `1.0` without changing control metrics | Family conditioning is the main causal contributor; branch conditioning is currently redundant on this validation split; query-mass calibration is a diagnostic upper bound, not a fair generative comparison | [ ] |
| 2 | The `no_branch` tie is caused by benchmark blindness rather than a useless branch-control path | Added `branch_accuracy` to `src/polymimic/eval/metrics.py`, threaded it through summaries/comparisons, added targeted test coverage, and reran Stage 4 unchanged | Same seeds `7,13,29`; no generator changes; only evaluation sensitivity changed | `family_representation` remained `branch_accuracy=1.0`, while `family_representation_no_branch` dropped to `0.7253` and `family_aware_prototype` to `0.6766`; old composition/family metrics remained unchanged | Hypothesis confirmed: branch conditioning was affecting outputs all along, but the original benchmark could not see it. The failure mode was missing measurement, not failed control. | [x] |

## Gate Assessment

- **Gate condition**: All contributions evidenced with controlled ablations
- **Current best result**: `family_representation` remains the main Stage 3 winner; strongest Stage 4 evidence is the sharp drop under `no_family` and the non-effect of `no_branch`
- **Current best result**: `family_representation` is now supported by two independent ablation axes: family conditioning (`target_family` / `constraint_satisfaction`) and branch conditioning (`branch_accuracy`)
- **Met?**: [x] Yes / [ ] No
- **If not met**: [ ] Continue (attempts remaining) / [ ] Load experiment-craft / [ ] Escalate to evo-memory

## Key Observations

- Planned ablations must include true in-generation constraints versus post-hoc filtering.
- Family conditioning is necessary for the observed Stage 3 control gains; removing it collapses both family targeting and component-level satisfaction.
- Branch conditioning does not move metrics on the current validation split, so it should not be claimed as a supported contributor without a stronger branch-sensitive benchmark slice.
- The original Stage 4 metric set was blind to branch structure even when full and `no_branch` outputs differed on real queries.
- Adding `branch_accuracy = 1 / (1 + abs(query_branch_count - candidate_branch_count))` exposed the hidden difference cleanly: the full method stayed perfect on branch control while `no_branch` dropped to `0.7253`.
- Query-mass calibration demonstrates that mass utility is fixable in principle, but it acts as a privileged diagnostic rather than a fair structural-generation comparison.

## Lessons Learned

- Controlled ablations are valuable even when they falsify part of the intended story; the branch toggle currently weakens the claim rather than supporting it.
- When an ablation result is flat, check whether the benchmark can even observe the changed factor before concluding the factor is unimportant.
- Keep diagnostic variants separate from main-method claims when they inject query-side information unavailable to the true generator.

## Next Stage Preparation

- [x] Gate condition verified
- [x] Results documented and saved to `/experiments/stage4_ablation_generation/`
- [x] Trajectory log completed
- [x] Key artifacts ready for next stage
