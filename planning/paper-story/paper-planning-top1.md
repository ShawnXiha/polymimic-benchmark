# Paper Planning — Reset Top-1 Direction

## Working Title

Constraint-Aware Generation and Evaluation of Polysaccharide-Inspired Candidates

Alternative titles:

- Toward Reproducible AI Polysaccharide Mimicry: Representation, Generation, and Evaluation
- A Reproducible Benchmark and Constraint-Aware Generator for Polysaccharide-Inspired Structures

## 0. Minimal Defensible Claim

Under matched data splits and matched constraint targets, a constraint-aware generation pipeline for polysaccharide-inspired candidates improves validity and target-family controllability while preserving meaningful novelty and diversity relative to simpler baselines.

## 1. Rejection-Risk Table

| Predicted Rejection Comment | Probability | Impact | Preemption Experiment / Edit | Deadline |
|---|---:|---:|---|---|
| Novelty is limited; this is standard constrained generation | 4 | 5 | Add explicit difference table vs glycan ML benchmarks and polymer generators; isolate polysaccharide-specific constraints and evaluation | Week 1 |
| Missing important baselines | 5 | 5 | Include rule-based, retrieval/post-hoc-filtering, string, graph, and unconstrained versions under matched settings | Week 2 |
| Results may reflect memorization | 5 | 5 | Add exact-duplicate, nearest-neighbor, and overlap audits | Week 3 |
| Utility claim is weak | 4 | 4 | Keep utility bounded; use one case study and avoid strong biological language | Week 3 |
| Biology is overstated | 5 | 5 | Add explicit scope limitation in Introduction and Conclusion | Week 1 |
| Evaluation is circular | 5 | 5 | Add non-circular metric and held-out-family stress test | Week 3 |

## 2. Story Design

### Task

Generate computational polysaccharide-inspired candidates that satisfy explicit structural constraints and remain useful for downstream screening.

### Challenge

Polysaccharides are difficult to represent, difficult to control during generation, and difficult to evaluate with domain-appropriate metrics. Existing glycan ML primarily targets prediction and representation learning rather than controllable generation. In addition, leakage and family overlap can easily make results look stronger than they are.

### Insight

Treating polysaccharide mimicry as **structural/statistical mimicry** within a structured constrained-generation problem enables a clearer benchmark: unified representation + explicit constraints + validator + reproducible evaluation.

### Contributions

1. Unified canonical representation for polysaccharide-inspired candidate generation
2. Constraint-aware generation framework
3. Reproducible evaluation protocol for validity, novelty, diversity, target-family controllability, utility, and leakage auditing
4. Repo-aligned artifact generation for figures and tables

### Advantages

- Higher controllability
- Better structural validity
- Cleaner evaluation than generic generation work
- Easier future extension to downstream screening or simulation

### Forward Narrative

Polysaccharide mimicry is appealing because it promises computational access to a large and underexplored design space, but progress is slowed by four linked problems: representation mismatch, weak controllability, underspecified evaluation, and benchmark leakage risk. Rather than aiming immediately at biological discovery, we define a narrower and more reproducible task: generate polysaccharide-inspired candidates under explicit structural constraints and evaluate them with a polysaccharide-specific protocol. This reframing lets us contribute a realistic first paper built around a benchmarkable method and a reproducible repo.

## 3. Module Motivation Mapping

| Module | What it does | Why it is needed | Technical advantage |
|---|---|---|---|
| Canonical parser | Standardizes source records | Heterogeneous formats otherwise break the pipeline | Reproducibility |
| Dual representation | Produces graph and string views | One view alone may be insufficient | Cleaner ablations |
| Constraint encoder | Encodes generation targets | The task requires controllability | Directly measurable contribution |
| Generator | Produces candidates | Core method block | Main comparison target |
| Validator | Checks candidate legality and interpretable rule compliance | Benchmark trust depends on deterministic checking | Trustworthy evaluation |
| Evaluation suite | Scores validity, novelty, diversity, target-family controllability, utility | Generic molecular metrics are insufficient | Benchmark contribution |

## 4. Core Claims to Support

| Claim ID | Claim Sentence | Planned Evidence |
|---|---|---|
| C1 | Explicit constraints improve validity and target compliance. | Main comparison table |
| C2 | Full method improves the control-vs-novelty trade-off over simpler baselines. | Main results plot |
| C3 | Generated outputs are not just replayed training examples. | Memorization audit |
| C4 | A bounded downstream utility signal can distinguish more useful candidates. | Utility case study |
| C5 | Constraint modules and representation choices are individually meaningful. | Ablation tables |
| C6 | The benchmark is trustworthy because splits, leakage, and validation are audited explicitly. | Dataset/split audit + validator sanity study |

## 5. Fallback Narrative

If novelty/diversity gains are weak, pivot to:

1. **Benchmark/resource framing**: the paper's strongest contribution is a reproducible task definition and evaluation suite.
2. **Control framing**: the strongest result is reliable satisfaction of user-specified structural constraints.
3. **Pipeline framing**: the contribution is a practical candidate-generation pipeline for future downstream work.

## 6. Honest Weakness to Include

Show one failure case where constraint tightness causes diversity collapse or repetitive candidates. This establishes credibility and defines the limit of the current approach.

## 7. Figure Design

### Figure 1 — Teaser

Known library + target constraints → generated candidates with improved validity and target-family control.

### Figure 2 — Method Overview

Canonical representation → constraint encoder → generator → evaluation suite.

### Figure 3 — Main Quantitative Results

Validity, constraint satisfaction, novelty, diversity, and target-family controllability by method.

### Figure 4 — Case Study

Representative generated candidates and nearest-neighbor comparison.

### Figure 5 — Failure Case

Constraint-tight regime where diversity collapses.

## 8. Timeline (4 Weeks)

### Week 4 — Freeze planning

- Finalize story, risks, and claims
- Finalize experiment table shells
- Draft Introduction v1

### Week 3 — Method planning

- Finalize method modules and pipeline figure
- Draft Method v1
- Send Intro + Method to advisor

### Week 2 — Experiment planning

- Finalize baseline set, memorization audit, utility case study, and non-circular metric
- Draft Experiments shell and Related Work outline

### Week 1 — Draft completion

- Complete planning package
- Write Abstract v1 and Conclusion scope boundary
- Prepare implementation handoff

## 9. Experiment Plan Summary

### Baselines

- Rule-based sampler
- Retrieval / post-hoc-filtering baseline
- String baseline
- Graph baseline
- Unconstrained version of our method
- Weak-constraint variant

### Metrics

- Validity
- Constraint satisfaction
- Novelty
- Diversity
- Uniqueness
- Target-family controllability
- Utility

### Mandatory analyses

- Memorization audit
- Dataset/split audit
- Validator sanity study
- Constraint ablation
- Representation ablation
- Failure-case analysis
