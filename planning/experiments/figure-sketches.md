# Figure Sketches: Constraint-Aware Polysaccharide-Inspired Generation Paper

## Overview

This document sketches the core figures for the reset paper. The figures are designed to highlight **novelty in controllable generation and benchmark evaluation**, not generic ML plumbing.

---

## Figure 1: Task Definition / Teaser Figure

### Purpose

Show the paper's value proposition in one glance: starting from known polysaccharide structures and user-specified structural constraints, the system produces candidate structures that are more valid and more controllable than standard baselines.

### Sketch

```text
Known polysaccharide library  +  user constraints
          │
          ▼
Constraint-aware generator
          │
          ▼
Generated candidate set
          │
          ├── higher validity
          ├── higher constraint satisfaction
          ├── preserved novelty/diversity
          └── bounded downstream utility
```

### Visual message

This is not “AI imagines molecules.” This is **controlled polysaccharide-inspired candidate generation** with measurable outcomes.

---

## Figure 2: Method Overview Figure

### Purpose

Present the three-part novelty clearly: unified representation, explicit constraints, and evaluation-aware generation.

### Mermaid-first sketch

```mermaid
flowchart LR
    accTitle: Method Overview Sketch
    accDescr: Overview of the constraint-aware polysaccharide-inspired generation framework from source data through representation, conditioned generation, and evaluation.

    src["Known polysaccharide records"] --> rep["Canonical representation\nstring + graph"]
    rep --> cond["Constraint encoder\ncomposition / branching / motif / complexity"]
    cond --> gen["Constraint-aware generator"]
    gen --> check["Validity and constraint checker"]
    check --> eval["Novelty / diversity / utility evaluation"]
    eval --> out["Ranked candidate set"]
```

### Visual rule

- Standard preprocessing boxes should be visually simple
- The **constraint encoder** and **generator** should be highlighted as the central novelty

---

## Figure 3: Main Quantitative Results Figure

### Purpose

Summarize the central quantitative story.

### Layout

- Panel A: Validity by method
- Panel B: Constraint satisfaction by method
- Panel C: Novelty vs diversity trade-off
- Panel D: Optional utility score comparison

### Key message

The full method should visually appear as the best **trade-off**, not necessarily the maximum on every single axis.

---

## Figure 4: Case Study Figure

### Purpose

Show example generated candidates and how they satisfy or violate target constraints.

### Layout

| Panel | Content |
|---|---|
| A | Target constraint specification |
| B | Example high-quality generated candidates |
| C | Candidate-to-training nearest-neighbor comparison |
| D | Motif or utility annotation |

### Key message

Readers should be able to see that generated outputs are not arbitrary strings; they are interpretable, constraint-linked candidates.

---

## Figure 5: Failure / Limitation Figure

### Purpose

Increase reviewer trust by showing where the method weakens.

### Layout

- Case 1: overly tight constraints reduce diversity
- Case 2: rare motif conditioning causes lower validity
- Optional small table: failure frequency by constraint type

### Key message

The framework improves controllability, but not without trade-offs.

---

## Table Planning Summary

| Table | Role |
|---|---|
| Table 1 | Dataset and task definitions |
| Table 2 | Main comparison results |
| Table 3 | Core ablation study |
| Table 4 | Constraint-type success/failure breakdown |
