# Legacy Deletion Audit

## Purpose

This file records which root-level planning documents still need compatibility copies, which ones are blocked by explicit dependencies, and which ones have already been removed from the repository root.

## Status categories

- `keep_for_now`: still referenced by active repo docs, indexes, or restart materials
- `blocked`: should not be touched yet because the remaining references are intentional or externally coupled
- `deleted`: root-level compatibility copy has already been removed; only the organized `planning/` copy remains

## Current audit

| Legacy root file | Status | Why |
|---|---|---|
| `paper-plan.md` | `keep_for_now` | Still referenced by `reset-roadmap.md` as historical contrast, so the root copy remains intentionally available |
| `experiment-plan.md` | `keep_for_now` | Still referenced by `reset-roadmap.md`; although most human-facing docs now point to `planning/experiments/experiment-plan.md`, the old path remains part of historical planning context |
| `figure-sketches.md` | `deleted` | Root-level compatibility copy removed after references were migrated; canonical copy remains at `planning/experiments/figure-sketches.md` |
| `story-design.md` | `blocked` | The repo-local skill documentation still references a `story-design.md` path in its own reference scheme; avoid deleting the root copy until that dependency is reviewed |
| `timeline.md` | `deleted` | Root-level compatibility copy removed after internal references were migrated to `planning/` |
| `paper-planning-top1.md` | `deleted` | Root-level compatibility copy removed after audit; canonical copy remains at `planning/paper-story/paper-planning-top1.md` |
| `paper-writing-handoff-top1.md` | `deleted` | Root-level compatibility copy removed after audit; canonical copy remains at `planning/paper-story/paper-writing-handoff-top1.md` |
| `experiment-execution-checklist-top1.md` | `deleted` | Root-level compatibility copy removed after audit; canonical copy remains at `planning/experiments/experiment-execution-checklist-top1.md` |
| `天然多糖计算机模拟研究思路.md` | `keep_for_now` | Explicitly referenced by `reset-roadmap.md` as preserved background context |
| `项目计划.md` | `keep_for_now` | Explicitly referenced by `reset-roadmap.md` as a reusable idea source |

## Completed deletion pass

The first real deletion pass completed for:

1. `paper-planning-top1.md`
2. `paper-writing-handoff-top1.md`
3. `experiment-execution-checklist-top1.md`

Their `planning/` copies are now the only canonical versions.

## Completed second deletion pass

The second deletion pass completed for:

1. `timeline.md`
2. `figure-sketches.md`

Their `planning/` copies are now the only canonical versions.

## Explicit non-goals

- This audit does not cover files referenced by skills that use their own bundled reference paths.
- This audit does not authorize deleting `paper-plan.md`, `experiment-plan.md`, or `story-design.md` yet.
