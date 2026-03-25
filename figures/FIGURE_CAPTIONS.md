# Figure Assets and Caption Guide

This file records the figure assets currently stored under `figures/` and how they map into the manuscript.

## Files

### `figures/method-overview-placeholder.tex`
- **Role**: Main pipeline figure for the paper.
- **Used in**: `paper.tex`, `aaai2026-paper.tex`, `iclr2026-paper.tex`.
- **Caption draft**: *Overview of the hierarchical-decoupling polysaccharide-inspired generation framework. Starting from curated polysaccharide records, the pipeline builds canonical representations, predicts composition from family/context signals (Stage 1), assembles branching/motif topology conditioned on predicted composition (Stage 2), and evaluates outputs with validator- and benchmark-level checks. The decoupling is motivated by the Mass Utility failure of coupled one-stage generation.*
- **Source**: Created in this repo from the validated project design in `planning/paper-story/paper-plan.md`, `planning/experiments/figure-sketches.md`, and the implemented Stage 1--4 pipeline. Root-level legacy copies are retained temporarily for compatibility.

### `figures/teaser-placeholder.tex`
- **Role**: Optional teaser figure for title page / introduction / first-page narrative.
- **Used in**: recommended for `iclr2026-paper.tex` or future camera-ready versions.
- **Caption draft**: *Teaser view of the paper's central shift: tuned retrieval and reranking remain stable but fail on benchmarked target-family control, whereas explicit family-conditioned generation achieves strong controllability while preserving novelty and diversity. Any transfer/generalization interpretation should be phrased as bounded low-support-family transfer-stress, not full held-out-family evaluation.*
- **Source**: Created in this repo from the validated Stage 2 vs. Stage 3 comparison results.

### `figures/failure-case-placeholder.tex`
- **Role**: Limitation/failure-case figure.
- **Used in**: `paper.tex` (Qualitative Case Studies section).
- **Caption draft**: *Qualitative success-vs-failure comparison (in-silico). Left: the full hierarchical generator satisfies family and branch/topology targets simultaneously (branch_accuracy: 1.0000). Right: a no-branch-control variant preserves family-level matching but degrades branching/topology fidelity (branch_accuracy: 0.7253), making the architectural effect visible at a glance. Bottom: the utility caveat remains separate---mass-aware diagnostic decoding can repair bounded utility but is not a fair deployment-time comparison because it injects privileged target-side mass. All checks are computational-only as reported in results/stage4_ablation/computational_validation_summary.json.*
- **Source**: Created in this repo from the Stage 4 diagnostic loop and utility caveat.

## How to build figure assets

Each figure source is a standalone TeX/TikZ file. Compile with:

```bash
cd figures
latexmk -pdf method-overview-placeholder.tex
latexmk -pdf teaser-placeholder.tex
latexmk -pdf failure-case-placeholder.tex
```

This will produce matching PDF assets that can be included with `\includegraphics`.
