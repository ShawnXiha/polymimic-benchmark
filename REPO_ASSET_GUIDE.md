# Repository Asset Guide

## Why this file exists

The repository root contains three different kinds of material at the same time:

1. active code and experiment assets
2. manuscript and submission assets
3. historical planning and scratch documents

This guide tells contributors which files are part of the active workflow and which ones are mostly archival context.

## Active code paths

These are the main directories and files you should touch when changing the runnable project:

- `src/`
- `scripts/`
- `tests/`
- `data/processed/`
- `results/`
- `CODEBASE_GUIDE.md`
- `README.md`
- `PROJECT_GUIDE.md`

## Active manuscript paths

These are the main paper-facing assets:

- `paper.tex`
- `supplementary.tex`
- `references.bib`
- `figures/`
- `Bioinformatics-Advances/`
- `BMC-Bioinformatics/`
- `Journal-of-Cheminformatics/`

## Execution tracking and research memory

These files and directories explain how the current state was reached:

- `experiments/`
- `memory/`
- `WORK_LOG.md`
- `RESTART_HERE.md`
- `reset-roadmap.md`

## Historical or planning-heavy root documents

These root-level files are useful for context but are not usually part of day-to-day code maintenance:

- `paper-plan.md`
- `experiment-plan.md`
- `direction-summary.md`
- `story-design.md`
- `idea-tree.md`
- `idea-rankings.md`
- `research-proposal.md`
- `research_ideation_output.md`
- `research_ideation_report.md`
- `research_request.md`
- `literature.md`
- Chinese planning notes at the repository root

For a staged future move plan, see `ROOT_ARCHIVE_PLAN.md`.
For a concrete old-path to new-path lookup, see `LEGACY_PATH_MAP.md`.
For deletion readiness, see `LEGACY_DELETION_AUDIT.md`.

The preferred organized copies live under `planning/`. The root now retains only the subset of historical planning files that still need compatibility or historical visibility.

## Generated or tool-produced artifacts

These files are usually not where you should start reading:

- `paper.pdf`, `supplementary.pdf`, `iclr2026-paper.pdf`
- `*.aux`, `*.bbl`, `*.blg`, `*.fls`, `*.fdb_latexmk`, `*.out`, `*.log`
- `paper.bak*`, `supplementary.bak*`
- placeholder figure PDFs in the repository root

## Practical maintenance rule

If you are unsure whether a file should be edited, ask:

1. Does it belong to the active code path?
2. Does it belong to the active manuscript path?
3. Is it only historical context or a generated artifact?

Only the first two categories should normally be changed during routine maintenance.
