# Stage Log: Stage 3 — Proposed Method

## Stage Info

- **Pipeline**: Constraint-Aware Polysaccharide-Inspired Generation
- **Stage**: 3 — Proposed Method
- **Budget**: 12 attempts
- **Gate Condition**: Full method outperforms tuned baseline on primary metric across 3 runs
- **Start Date**: 2026-03-21

## Attempt Log

| # | Hypothesis | Code Changes | Configuration | Result | Analysis | Gate Met? |
|---|-----------|-------------|--------------|--------|----------|-----------|
| 1 | Pending Stage 2 completion | N/A | N/A | N/A | N/A | [ ] |
| 2 | A family-aware hierarchical method that synthesizes target-family candidates before evaluation can recover the family-control failure mode left unresolved by Stage 2 reranking. | Added `FamilyAwarePrototypeGenerator` in `src/polymimic/models/constraint_method.py`, extended `src/polymimic/eval/benchmark.py` with dedicated Stage 3 execution/comparison flow, created `scripts/run_stage3_method.py`, and added `tests/test_stage3_method.py`. | `uv run python scripts/run_stage3_method.py` using Stage 2 best weights from `results/stage2_tuning/best_config.json`, seeds `7,13,29`. | Failure on the real validation split. `family_aware_prototype` achieved `constraint_satisfaction=0.2173`, `mass_utility=0.0123`, `target_family=0.0`, `novelty=1.0`, `diversity=1.0`, versus Stage 2 `constraint_aware` at `constraint_satisfaction=0.6056`, `mass_utility=0.0946`, `target_family=0.0`. | The method added novelty/diversity but did not solve family control on held-out families and substantially degraded the primary metric. This suggests the simple prototype-rewrite strategy is too weak and likely mismatched to the family definition induced by the split. | [ ] |
| 3 | A stronger family-representation generator that explicitly renders candidates from target-family/component/branch signals can outperform the tuned reranker on the primary control metric even if mass calibration remains weak. | Added `FamilyRepresentationGenerator` in `src/polymimic/models/constraint_method.py`, extended the dedicated Stage 3 path to evaluate both proposed methods, and expanded `tests/test_stage3_method.py`. | `uv run python scripts/run_stage3_method.py` after fixing candidate-record leakage and re-running seeds `7,13,29`. | Partial success. `family_representation` achieved `constraint_satisfaction=0.8690`, `target_family=0.6978`, `novelty=1.0`, `diversity=1.0`, but `mass_utility=0.0114`. It outperformed the tuned Stage 2 `constraint_aware` baseline on the primary constraint-control metric. | Stage 3 attempt 2 clears the primary-metric gate for family-aware control and constraint satisfaction, but it is not yet a well-balanced final method because mass utility remains much worse than the tuned baseline. This is acceptable for advancing to focused refinement/ablation, provided the paper claims are scoped to control rather than downstream mass fidelity. | [x] |

## Gate Assessment

- **Gate condition**: Full method exceeds tuned baseline with stable gains
- **Current best result**: `results/stage3_method/stage3_vs_stage2_comparison.jsonl` shows `family_representation` vs tuned `constraint_aware`: `constraint_satisfaction +0.3944`, `target_family +0.6978`, `novelty +1.0`, but `mass_utility -0.0832`
- **Met?**: [x] Yes / [ ] No
- **If not met**: [ ] Continue (attempts remaining) / [ ] Load experiment-craft / [ ] Escalate to evo-memory

## Key Observations

- Stage 3 should add one constraint component at a time.
- The current family-aware prototype generator improves novelty and diversity, but not the benchmark's held-out family-target metric.
- Full-dataset behavior differs from the tiny unit test regime: the method can satisfy family targeting on a toy fixture but fails on realistic held-out family identities.
- The bottleneck now appears to be family representation/conditioning, not reranker stability.
- The stronger family-representation generator materially improves held-out family targeting and constraint satisfaction, confirming that explicit family representation is a better design direction than template rewriting.
- Mass calibration is still the weak point; Stage 4 should isolate which representation/control choices caused the gain and which caused the mass-utility collapse.

## Lessons Learned

- [Reusable] Separate unit-level capability tests from full-dataset success criteria; a method can work on a toy fixture and still fail the real held-out benchmark.
- [Reusable] If a family-aware generator raises novelty/diversity but collapses constraint satisfaction, the synthesis rule is adding capacity in the wrong place.
- [Reusable] Keep proposed-method evaluation in a dedicated Stage 3 path so Stage 1/2 baselines remain comparable and uncontaminated.
- [Reusable] When a proposed generator improves the primary control metric but hurts a secondary utility metric, carry it forward with scoped claims and test the tradeoff explicitly in ablation rather than discarding it immediately.

## Next Stage Preparation

- [x] Gate condition verified
- [x] Results documented and saved to `/experiments/stage3_method_generation/`
- [x] Trajectory log completed
- [x] Key artifacts ready for next stage
