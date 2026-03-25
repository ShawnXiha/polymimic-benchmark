# 4-Week Timeline: Reset Paper Planning and Execution

## Overview

This timeline assumes the project is moving from a planning-heavy repository into a code-backed paper workflow. The timeline mixes **code milestones** and **paper milestones** because the new paper must be written only around reproducible outputs.

---

## Week 1: Scope Freeze and Data Layer

### Goals

- Freeze claim surface and paper framing
- Finalize story design and experiment matrix
- Build initial data schema and dataset preparation plan

### Deliverables

- `planning/paper-story/story-design.md` updated
- `planning/experiments/experiment-plan.md` updated
- `planning/experiments/figure-sketches.md` updated
- `scripts/prepare_dataset.py` scaffold planned
- Introduction outline drafted

### Critical checkpoint

By the end of Week 1, the project must know:

1. the primary data format
2. the benchmark split strategy
3. the exact main comparison table columns

---

## Week 2: Baselines and Method Skeleton

### Goals

- Build baseline implementation plan and config structure
- Draft Method section around representation, constraints, and generator
- Lock pipeline figure and main quantitative figure structure

### Deliverables

- Baseline family list fixed
- Method subsection outline complete
- Figure 1 and Figure 2 sketches finalized
- Advisor-ready Introduction + Method draft

### Critical checkpoint

By the end of Week 2, there must be no ambiguity about what counts as:

- rule-based baseline
- retrieval / post-hoc-filtering baseline
- graph baseline
- string baseline
- unconstrained ablation

---

## Week 3: Evaluation Logic and Result Shell

### Goals

- Finalize evaluation protocol before heavy result writing
- Draft Experiments section shell
- Predefine stress tests, memorization audit, and failure-case reporting
- Finalize validator sanity study and dataset/split audit plan

### Deliverables

- Claim-to-experiment matrix frozen
- Main result table shell
- Ablation table shell
- Failure-case figure plan
- Related Work outline drafted

### Critical checkpoint

By the end of Week 3, every paper claim must map to a future script-generated artifact.

---

## Week 4: Full Draft Preparation

### Goals

- Write the first full paper draft around planned artifacts
- Tighten limitations and fallback narrative
- Prepare paper-writing handoff package

### Deliverables

- Full planning-complete draft package
- Abstract v1
- Related Work v1
- Conclusion with explicit limitations
- Clear next engineering action list

### Critical checkpoint

By the end of Week 4, the repo should be ready to transition from planning to direct code implementation without changing the paper framing again.

---

## Timeline Rule

If code reality contradicts any paper claim, **the claim must shrink before the code expands**. This prevents another planning/code mismatch.
