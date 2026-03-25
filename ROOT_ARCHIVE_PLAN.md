# Root Archive Plan

## Goal

The repository root currently mixes active assets with historical planning notes. This file groups the planning-heavy root documents so they can be archived later without guessing what belongs together.

## Keep at root

These are active entry points and should remain easy to find:

- `README.md`
- `PROJECT_GUIDE.md`
- `CODEBASE_GUIDE.md`
- `REPO_ASSET_GUIDE.md`
- `RESTART_HERE.md`
- `reset-roadmap.md`
- `WORK_LOG.md`
- `paper.tex`
- `supplementary.tex`
- `references.bib`

## Suggested future archive groups

Status: organized copies have been created under `planning/`, and some low-risk root-level compatibility files have already been removed. The remaining root-level files listed below are the ones still intentionally retained.

### `planning/paper-story/`

- `paper-plan.md`
- `story-design.md`
- `direction-summary.md`

### `planning/experiments/`

- `experiment-plan.md`

### `planning/ideation/`

- `idea-tree.md`
- `idea-rankings.md`
- `research-proposal.md`
- `research_ideation_output.md`
- `research_ideation_report.md`
- `research_request.md`
- `literature.md`

### `planning/legacy-notes/`

- `天然多糖计算机模拟研究思路.md`
- `项目计划.md`

## Move policy

When moving any of these files later:

1. Move one group at a time.
2. Update links in `README.md`, `PROJECT_GUIDE.md`, and `REPO_ASSET_GUIDE.md`.
3. Do not move anything that is still referenced by scripts or manuscript build instructions without first updating those references.
4. Check `LEGACY_PATH_MAP.md` before deleting any root-level compatibility copy.
5. Check `LEGACY_DELETION_AUDIT.md` before deleting any root-level compatibility copy.

## Why this is a plan, not an immediate move

Several root documents are still part of the current project narrative or restart workflow. Keeping only that subset avoids breaking paths while still giving contributors a clear cleanup target.
