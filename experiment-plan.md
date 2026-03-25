# Experiment Plan: Constraint-Aware Polysaccharide-Inspired Generation

## Overview

本文档规划新的实验主线。核心原则是：**每个实验都必须直接服务于一个可 defend 的论文 claim**，并且所有结果都应由未来 repo 脚本自动再生。

---

## 1. Paper Information

- **Working title**: Constraint-Aware Generation and Evaluation of Polysaccharide-Inspired Candidates
- **Paper type**: Benchmark / resource paper with a generation case study
- **Primary objective**: Build a reproducible pipeline for generating and evaluating polysaccharide-inspired candidates under explicit structural constraints
- **Scope boundary**: Computational candidates only; no wet-lab or strong biological efficacy claims

---

## 2. Claim-to-Experiment Mapping

| Claim ID | Claim | Required Evidence |
|---|---|---|
| C1 | Explicit constraints improve validity and controllability | Main comparison table |
| C2 | The proposed method preserves useful novelty/diversity while improving control | Main results plot/table |
| C3 | Results are not driven by memorization | Nearest-neighbor overlap + novelty audit |
| C4 | The system has bounded downstream usefulness on a non-circular metric | Utility case study |
| C5 | Individual constraint modules matter | Ablation table |
| C6 | The benchmark is trustworthy and reproducible | Dataset/split audit + validator sanity study + multi-seed stability |

---

## 3. Comparison Experiments

### 3.1 Dataset / Task Setup

| Task | Input | Output | Purpose |
|---|---|---|---|
| T1: Unconditional generation | Training library only | Candidate set | Baseline generative quality |
| T2: Constraint-conditioned generation | Target composition / branching / motif signals | Candidate set | Main task |
| T3: Utility-oriented selection | Generated candidates + utility scorer | Ranked set | Bounded downstream value |

### 3.2 Candidate Data Sources

| Data Source Type | Role |
|---|---|
| Public glycan or polysaccharide structure records | Primary training/evaluation source |
| Curated canonicalized subset | Main benchmark split |
| Family-aware held-out split | Main generalization test |
| Optional held-out motif subset | Hard-set generalization test |

### 3.3 Baseline Families

| Baseline Category | Example Style | Why Include |
|---|---|---|
| Rule-based sampler | Frequency- or grammar-driven candidate construction | Sanity floor for structured validity |
| Retrieval / post-hoc-filtering baseline | Retrieve or generate-then-filter candidates after the fact | Distinguishes true constraint-aware generation from filtering |
| Descriptor/string baseline | Token-based sequence model or simple autoregressive baseline | Tests whether graph structure is actually needed |
| Graph baseline | GNN-based conditional generator or structured decoder | Stronger structural baseline |
| Unconstrained generator | Same backbone without explicit constraints | Isolates the value of constraints |
| Weak-constraint variant | Partial constraints only | Tests whether full control matters |

### 3.4 Primary Metrics

| Metric | Direction | Why It Matters |
|---|---|---|
| Validity | ↑ | Measures whether outputs satisfy structure syntax and basic legality |
| Constraint Satisfaction | ↑ | Main controllability metric |
| Novelty | ↑ | Prevents trivial copying |
| Diversity | ↑ | Avoids mode collapse |
| Uniqueness | ↑ | Prevents duplicate-heavy outputs |
| Target-family coverage / controllability | ↑ | Measures whether outputs actually match intended target families |

### 3.5 Secondary Metrics

| Metric | Direction | Why It Matters |
|---|---|---|
| Nearest-neighbor distance to training set | ↑ | Memorization stress test |
| Constraint violation profile | ↓ | Shows where failures happen |
| Utility score | ↑ | Adds bounded downstream relevance |
| Calibration of generated set by constraint type | ↑ | Shows controllability reliability |
| Multi-seed variance | ↓ | Ensures results are not a one-run artifact |

---

## 4. Main Comparison Table Design

| Method | Validity | Constraint Satisfaction | Novelty | Diversity | Target-Family Coverage | Utility | Notes |
|---|---:|---:|---:|---:|---:|---|
| Rule-based sampler |  |  |  |  |  | Structural floor |
| Retrieval/post-hoc filter |  |  |  |  |  | True control vs filtering |
| String baseline |  |  |  |  |  | Simpler representation |
| Graph baseline |  |  |  |  |  | Strong structural baseline |
| Unconstrained version of ours |  |  |  |  |  | Isolates control benefit |
| Full method (ours) |  |  |  |  |  | Main result |

---

## 5. Ablation Study Plan

### 5.1 Core Ablation Table

| Configuration | What Changes | Expected Result |
|---|---|---|
| Full model | None | Best overall controllability-performance trade-off |
| w/o composition constraint | Remove composition target channel | Validity may remain, control drops |
| w/o branching constraint | Remove branching signal | Branch-specific compliance drops |
| w/o motif constraint | Remove motif preservation target | Utility/motif retention drops |
| w/o dual representation | Use only graph or only string | Weaker control or weaker generality |
| w/o utility-aware ranking | Remove final scoring layer | Lower downstream usefulness |
| post-hoc filter only | Generate first, enforce later | Tests whether true in-generation constraints matter |

### 5.2 Design-Choice Small Tables

**Table A: Representation choice**

| Variant | Description | Expected Result |
|---|---|---|
| Dual view (ours) | Graph + canonical string | Best |
| Graph only | Structured but less canonicalized | Competitive but weaker |
| String only | Easier to implement, weaker structural control | Clearly weaker on constraints |

**Table B: Constraint granularity**

| Variant | Description | Expected Result |
|---|---|---|
| Full constraints | Composition + branching + motif + complexity | Best control |
| Composition only | Coarse control | Misses topology |
| Composition + branching | Mid-level control | Misses motif fidelity |

**Table C: Utility strategy**

| Variant | Description | Expected Result |
|---|---|---|
| Utility-aware reranking | Post-generation selection using bounded utility signal | Best utility |
| No reranking | Raw generative outputs only | Lower practical value |

---

## 6. Memorization and Leakage Audit

This section is mandatory.

| Check | Why Needed |
|---|---|
| Exact duplicate rate vs training set | Prevent trivial copying |
| Near-neighbor similarity histogram | Detect replay behavior |
| Held-out motif subset performance | Evaluate limited generalization |
| Split-by-family analysis | Ensure gains are not isolated to one subfamily |

## 6.1 Dataset and Split Audit

This section is mandatory and should be completed before model claims harden.

| Audit | Why Needed |
|---|---|
| Deduplication audit | Avoid repeated structures inflating performance |
| Family-aware split audit | Prevent close-family leakage |
| Linkage / stereochemistry consistency audit | Ensure the representation layer is not silently corrupting structure identity |
| Record-count summary by family | Make benchmark imbalance visible |

## 6.2 Validator Sanity Study

| Check | Why Needed |
|---|---|
| Deterministic repeat run | Validator must be reproducible |
| Known-invalid examples are rejected | Validator must catch meaningful failures |
| Known-valid examples are accepted | Validator must not be overly harsh |
| Interpretable failure reporting | Reviewer trust depends on error transparency |

---

## 7. Utility Case Study

Choose **one** bounded utility signal for the first paper.

Important: the utility signal should not be a direct restatement of the same rules already hard-coded into generation.

Recommended options:

1. **Motif retention / recovery** — best if data is limited and interpretation is simple
2. **Surrogate property predictor score** — best if a light prediction baseline exists
3. **Docking-ready filter score** — only as a downstream, clearly secondary case study

### Utility Table

| Method | Utility Score | Validity | Constraint Satisfaction | Note |
|---|---:|---:|---:|---|
| Best baseline |  |  |  |  |
| Full method |  |  |  |  |

---

## 8. Stress Tests and Failure Cases

At least one figure/table must show failure or scope boundary.

| Stress Test | Purpose |
|---|---|
| Very tight constraints | Show diversity collapse risk |
| Rare motif conditioning | Show hard-case behavior |
| OOD family split | Show current generalization limit |
| Non-circular utility mismatch case | Show that high rule satisfaction does not guarantee downstream usefulness |

---

## 9. Artifact Expectations

The experiment pipeline should eventually produce:

- one main comparison table
- one ablation table
- one novelty/diversity plot
- one utility case-study figure/table
- one failure-case figure
- one dataset/split audit table
- one validator sanity table

## 10. Reproducibility Requirement

For every main comparison, run multiple random seeds and report basic variance. The paper must not rely on a single lucky run.

If any of these cannot be generated reproducibly from scripts, they should not become central paper evidence.
> Compatibility note: the preferred organized copy of this document now lives at `planning/experiments/experiment-plan.md`. This root-level file is retained temporarily to avoid breaking historical references.
