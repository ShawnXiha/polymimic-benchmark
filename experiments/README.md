# Experiments Guide

This directory stores experiment execution context, not just final outputs.

## What lives here

| Path | Role |
|---|---|
| `pipeline-tracker.md` | High-level stage status, best findings, and handoff checklist |
| `trajectory-summary.md` | Condensed view of experiment progress |
| `stage1_baseline/`, `stage2_tuning/`, `stage3_method/`, `stage4_ablation/` | Stage-specific trajectory logs and execution records |
| `stage*_generation/` | Generation-oriented logs associated with each stage |
| `run-matrix.md` | Notes on run combinations / execution planning |
| `assets/` | Supporting experiment assets |

## How to use this directory

- Read `pipeline-tracker.md` first to understand stage status and best findings.
- Use the per-stage `trajectory.md` files to understand what was attempted and why.
- Use `results/` for canonical metric outputs; use `experiments/` for run history and rationale.

## Relationship to `results/`

- `experiments/` = execution trace and narrative context
- `results/` = canonical machine-readable outputs used by the paper and summaries
