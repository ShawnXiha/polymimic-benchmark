# Paper Plan: Constraint-Aware Generation and Evaluation of Polysaccharide-Inspired Candidates

## Document Overview

This document consolidates the paper-level plan for the reset project direction. The paper is framed as a **benchmark/resource paper with a constraint-aware generation case study**, centered on reproducible polysaccharide-inspired generation and evaluation.

---

## Narrow Core Claim

> In polysaccharide-inspired generation, explicit structural constraints and a unified representation layer substantially improve candidate validity and target-family controllability while preserving meaningful novelty and diversity relative to existing libraries.

This is the claim that must remain defensible even if downstream utility gains are modest.

## Expanded Claims (Only if supported)

1. Constraint-aware generation outperforms matched unconstrained and post-hoc-filtered baselines on validity/novelty trade-off.
2. Representation choices matter: graph-plus-string dual views improve controllable generation.
3. The evaluation suite itself is a reusable benchmark contribution for future glycan/polysaccharide generation work.
4. A bounded downstream utility metric shows that generated candidates are useful for later screening tasks.

---

## Contribution Surface

| Layer | Contribution |
|---|---|
| Representation | Canonicalized string and graph views for polysaccharide-inspired structures |
| Method | Constraint-aware generator with explicit control signals |
| Evaluation | Validator, family-aware splits, leakage audit, validity/novelty/diversity/constraint satisfaction, and non-circular utility protocol |
| Resource | Reproducible repo with scriptable end-to-end artifact generation |

---

## Scope Boundaries

### In Scope

- Computational candidate generation
- Structural/statistical and benchmark-style evaluation
- One bounded utility case study
- Reproducible code and artifacts

### Out of Scope

- Wet-lab validation
- Claims of actual biological efficacy
- Full physical realism of polysaccharide dynamics
- Broad therapeutic discovery conclusions

---

## Files Generated for Paper Planning

| File | Purpose |
|---|---|
| `/planning/paper-story/story-design.md` | Narrative, rejection-risk thinking, module motivations |
| `/planning/experiments/experiment-plan.md` | Main comparison plan, ablations, utility case study |
| `/planning/experiments/figure-sketches.md` | Teaser and main figure concepts |
| `/planning/paper-story/timeline.md` | 4-week code+paper planning schedule |
| `/reset-roadmap.md` | Project-level source of truth above paper scope |

---

## Planned Paper Structure

| Section | Role |
|---|---|
| Introduction | Define the generation gap between glycan ML and practical polysaccharide-inspired generation |
| Method | Present representation layer, validator, constraint-aware generator, and evaluation suite |
| Experiments | Show dataset audit, baseline comparison, ablations, and bounded utility case study |
| Related Work | Position against glycan ML benchmarks, polymer generation, and constrained molecular generation |
| Conclusion | Emphasize reproducible computational candidate generation, not biological validation |

---

## Paper Success Criteria

The paper is considered ready only if:

1. Every main figure/table is script-generated from repo outputs.
2. Dataset and split audits rule out obvious leakage and family overlap concerns.
3. Novelty analysis rules out trivial memorization.
4. The baseline set spans rule-based, retrieval/post-hoc-filtered, graph-based, and string-based families.
5. At least one utility metric is reported without overclaiming its meaning.
6. The conclusion explicitly states the scope boundary of computational candidate generation.
> Compatibility note: the preferred organized copy of this document now lives at `planning/paper-story/paper-plan.md`. This root-level file is retained temporarily to avoid breaking historical references.
