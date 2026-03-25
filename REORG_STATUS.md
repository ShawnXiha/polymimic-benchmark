# Reorganization Status

## Current state

The repository reorganization is in an intermediate but stable state.

- `planning/` is now the preferred organized location for planning-heavy documents.
- Several low-risk root-level compatibility copies have already been removed.
- A smaller set of root-level historical files remains intentionally retained for compatibility, restart flow, or historical comparison.

## Canonical guidance order

If you need to understand the current structure, read these in order:

1. `README.md`
2. `CODEBASE_GUIDE.md`
3. `REPO_ASSET_GUIDE.md`
4. `LEGACY_PATH_MAP.md`
5. `LEGACY_DELETION_AUDIT.md`

## Already removed from root

- `paper-planning-top1.md`
- `paper-writing-handoff-top1.md`
- `experiment-execution-checklist-top1.md`
- `timeline.md`
- `figure-sketches.md`

Their canonical copies now live only under `planning/`.

## Intentionally still retained at root

- `paper-plan.md`
- `experiment-plan.md`
- `story-design.md`
- `direction-summary.md`
- `idea-tree.md`
- `idea-rankings.md`
- `research-proposal.md`
- `research_ideation_output.md`
- `research_ideation_report.md`
- `research_request.md`
- `literature.md`
- Chinese legacy planning notes

## Why the reorganization stops here for now

The remaining root-level planning files still have at least one of these properties:

- they are referenced by restart or roadmap documents
- they preserve historical contrast for the narrowed project scope
- they are coupled to skill-level or workflow-level path assumptions

## Safe next move later

If cleanup resumes later, the next action should be another audit pass on:

- `paper-plan.md`
- `experiment-plan.md`
- `story-design.md`

Do not delete any of them without re-checking `LEGACY_DELETION_AUDIT.md`.
