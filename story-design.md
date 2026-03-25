# Story Design: Constraint-Aware Polysaccharide-Inspired Generation

## Pre-Planning: Mock Rejection Letter

### Top 5 Likely Reviewer Objections

**Rejection 1: Limited novelty — this is just molecular generation applied to glycans.**

- **Preemption**: Isolate what is domain-specific and non-trivial: polysaccharide representation, branching/composition constraints, and evaluation protocol tailored to polysaccharide-inspired candidates rather than generic small molecules.

**Rejection 2: The work lacks a strong benchmark or fair baseline set.**

- **Preemption**: Include rule-based, retrieval/post-hoc-filtering, graph-based, and string-based baselines under matched data splits and matched constraint targets.

**Rejection 3: Generated candidates may only memorize the training set.**

- **Preemption**: Add novelty, nearest-neighbor overlap, and train-test leakage analyses. Include one explicit memorization stress test.

**Rejection 4: The evaluation focuses on generic generative metrics rather than task utility.**

- **Preemption**: Add at least one downstream utility signal, such as motif retention, surrogate property prediction, or docking-ready filter scores as a bounded case study.

**Rejection 5: Biological relevance is overstated.**

- **Preemption**: State clearly that outputs are computational candidates, not experimentally validated polysaccharides. Frame the paper as a method/resource contribution.

**Rejection 6: Evaluation is circular because generation rules and evaluation rules are the same.**

- **Preemption**: Add at least one non-circular evaluation axis not directly optimized by the generation rules, such as held-out family coverage, motif-recovery behavior on a held-out subset, or a bounded downstream utility scorer.

---

## Rejection-to-Experiment Mapping

| Rejection Risk | Preemptive Analysis or Experiment | Where It Appears |
|---|---|---|
| Limited novelty | Difference table vs glycan ML benchmarks and polymer generators | Introduction, Related Work |
| Missing baselines | Matched baseline comparison table including retrieval/post-hoc filtering | Experiments |
| Training-set memorization | Novelty + overlap + nearest-neighbor audit | Experiments, Supplement |
| Weak utility | Motif/surrogate utility case study | Experiments |
| Overclaiming biology | Explicit scope boundary and limitation paragraph | Introduction, Conclusion |
| Circular evaluation | Non-circular stress test and held-out-family metric | Experiments |

---

## Core Story Elements

### Task

Generate and evaluate **polysaccharide-inspired candidates** that satisfy explicit structural constraints while remaining diverse and non-trivial relative to known polysaccharide structures.

### Challenge

Existing glycan ML work is strong on representation learning and prediction, but much weaker on **constraint-aware generation** for polysaccharide-inspired structures. This gap is difficult because:

1. **Representation is awkward**: polysaccharides are branched, heterogeneous, and not naturally captured by standard linear molecular formats.
2. **Validity is domain-specific**: a candidate can be syntactically valid as a graph/string yet still violate polysaccharide-specific composition or branching expectations.
3. **Evaluation is underspecified**: generic generation metrics do not fully answer whether candidates are useful as structurally/statistically polysaccharide-inspired candidates.
4. **Overclaim risk is high**: it is easy to imply biological realism without evidence.
5. **Benchmark rigor matters**: leakage, family overlap, and tautological evaluation can make apparent gains meaningless.

### Insight

The problem becomes tractable if generation is treated as a **constraint-aware structured search problem** rather than unconstrained molecular creativity. A unified representation layer plus explicit structural constraints plus a polysaccharide-specific evaluation suite can turn an otherwise vague mimicry task into a reproducible benchmarkable problem, especially if structural/statistical mimicry is defined operationally instead of biologically.

### Contributions

1. A unified representation workflow for polysaccharide-inspired candidates using canonical string and graph views.
2. A constraint-aware generation method that explicitly targets composition, branching, motif, and complexity requirements.
3. A reproducible benchmark/evaluation protocol covering validity, constraint satisfaction, novelty, diversity, non-circular utility, and leakage audits.
4. A repo that regenerates the main paper artifacts from data preparation through evaluation and figure generation.

### Advantages

- More valid candidates under explicit structural constraints
- Better control over what gets generated
- A clearer benchmark task for future glycan/polysaccharide generation work
- Lower reviewer attack surface than broad biological discovery claims

---

## Forward Narrative

Polysaccharides are structurally rich biomacromolecules whose branching patterns, compositions, and motifs are central to their functional behavior, yet this same complexity makes them difficult to represent and design computationally. Recent glycan machine learning has improved representation learning, benchmarking, and prediction, but generation remains comparatively underdeveloped, especially when the goal is not arbitrary molecules but **polysaccharide-inspired candidates that satisfy explicit structural constraints**. We therefore define mimicry operationally as **structural/statistical resemblance to curated polysaccharide target families under explicit rules** and introduce a reproducible pipeline that combines unified representation, constraint-aware generation, a validator, and polysaccharide-specific evaluation. Rather than claiming biological equivalence, our goal is narrower and more defensible: generate computational candidates that are structurally plausible, controllable, diverse, and useful enough to support downstream hypothesis generation.

---

## Module Motivation Mapping

| Module | What it does | Why it is needed | Technical advantage |
|---|---|---|---|
| Canonical representation layer | Converts source records into aligned string and graph forms | Raw glycan/polysaccharide formats are heterogeneous | Creates a stable software and experiment interface |
| Constraint encoder | Encodes target composition, branching, motif, and length signals | The task is controlled generation, not free generation | Makes the problem measurable and ablatable |
| Generator | Produces candidate structures conditioned on constraints | Unconstrained generation does not test mimicry usefulness | Supports explicit control and structured comparison |
| Validator | Deterministically checks validity and interpretable structural rule compliance | Reviewers will attack opaque or ad hoc rule checking | Makes the benchmark trustworthy and reproducible |
| Validity checker | Verifies structural legality and syntax rules | Generic molecular validity is insufficient | Prevents inflated scores from malformed outputs |
| Novelty/diversity evaluator | Quantifies non-memorization and coverage | Reviewer trust depends on proving non-trivial generation | Separates real generation from training-set replay |
| Utility evaluator | Measures at least one downstream use signal not identical to generation rules | Pure generative metrics are too weak alone | Adds practical value without overclaiming biology |

---

## Core Claims to Support

| Claim ID | Claim Sentence | Planned Evidence |
|---|---|---|
| C1 | Explicit structural constraints substantially improve valid candidate generation. | Main comparison table on validity and constraint satisfaction |
| C2 | The proposed representation-plus-constraint design yields a better validity/novelty trade-off than unconstrained or weakly constrained baselines. | Main results table + novelty/diversity plot |
| C3 | Gains do not come from memorizing the training library. | Nearest-neighbor overlap analysis + memorization audit |
| C4 | The method remains useful when evaluated with at least one bounded non-circular downstream utility metric. | Utility case-study table/plot |
| C5 | Different constraint types contribute differently and can be isolated cleanly. | Ablation table |
| C6 | The benchmark itself is reliable because data leakage and family-overlap issues are audited explicitly. | Dataset/split audit table |

---

## Fallback Narrative

If top-line novelty/diversity gains are modest, pivot to one of these:

1. **Control framing**: The strongest result is not raw novelty, but reliable constraint satisfaction.
2. **Reproducibility framing**: The main value is a clean benchmark/resource pipeline for future glycan generation work.
3. **Practical framing**: The method provides a controllable candidate proposal mechanism for downstream screening workflows.

---

## Honest Weakness to Include

Include one controlled failure mode where tight constraints collapse diversity or where graph-valid candidates still look chemically repetitive. This defines the boundary: the framework improves control and plausibility, but does not solve full biochemical realism or functional mimicry.
> Compatibility note: the preferred organized copy of this document now lives at `planning/paper-story/story-design.md`. This root-level file is retained temporarily to avoid breaking historical references.
