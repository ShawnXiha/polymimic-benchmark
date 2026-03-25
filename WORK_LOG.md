# Work Log

## What was done

- Added `REORG_STATUS.md` as a single-page snapshot of the repository reorganization state, including what has already been removed from the root and what is still intentionally retained.
- Removed the second audited root-level compatibility copies: `timeline.md` and `figure-sketches.md`.
- Removed the first three audited root-level compatibility copies: `paper-planning-top1.md`, `paper-writing-handoff-top1.md`, and `experiment-execution-checklist-top1.md`.
- Added `LEGACY_DELETION_AUDIT.md` to separate root-level planning files that are still intentionally retained from the small set that is nearing safe deletion.
- Added compatibility notes at the top of the main migrated root-level planning documents so readers are redirected to the preferred `planning/` copies even when they open the legacy paths first.
- Updated `planning/` copies so their internal references now point to the organized `planning/` paths rather than back to root-level historical files.
- Added `LEGACY_PATH_MAP.md` to make old-to-new planning-path migration explicit for future cleanup passes.
- Updated one publisher-facing file index entry and the data-method docs so the preferred experiment-plan path now points at `planning/experiments/experiment-plan.md`.
- Added a second compatibility-preserving copy pass into `planning/` for `paper-plan.md`, `story-design.md`, `timeline.md`, `figure-sketches.md`, and `experiment-plan.md`.
- Updated major human-facing references so docs now prefer `planning/` paths for paper-story and experiment-planning materials while root-level originals remain temporarily available.
- Created a compatibility-preserving `planning/` archive tree and copied the first batch of planning-heavy documents into organized subdirectories without breaking old root-level paths.
- Added `planning/README.md` and updated archive guidance so contributors know the `planning/` copies are preferred while root-level originals remain temporarily for compatibility.
- Expanded `.gitignore` for local workspace noise and LaTeX backup clutter, including broad `*.bak*`, `pdflatex*.fls`, `.opencode/`, and `.sisyphus/` patterns.
- Added `ROOT_ARCHIVE_PLAN.md` to group historical root-level planning documents into future archive buckets without breaking current paths.
- Added `REPO_ASSET_GUIDE.md` to separate active code/manuscript assets from historical planning files and generated build artifacts at the repository root.
- Added `tests/README.md` and expanded test-file docstrings so the test suite now documents what contract each file protects.
- Added CLI-level docstrings to Stage 1-4 runner scripts to clarify which stage each script owns and what artifact bundle it writes.
- Added `CODEBASE_GUIDE.md` as a code-first map of the repository, including execution flow, schema contract, directory ownership, and maintenance guidance.
- Added docstrings and targeted comments in `scripts/prepare_dataset.py`, `src/polymimic/data/glycoshape.py`, `src/polymimic/data/constraints.py`, `src/polymimic/models/baselines.py`, `src/polymimic/models/constraint_method.py`, `src/polymimic/eval/metrics.py`, and `src/polymimic/eval/benchmark.py`.
- Fixed the tabular fallback path in `scripts/prepare_dataset.py` so generic table sources materialize the same processed-record schema as archive-backed sources.
- Updated `data/README.md` into a bilingual index for raw data, processed data, methods, and results.
- Aligned the root `README.md` data-package section with the new `data/` documentation structure.
- Created three journal-specific submission packs:
  - `Journal-of-Cheminformatics/`
  - `Bioinformatics-Advances/`
  - `BMC-Bioinformatics/`
- For each journal pack, added:
  - `README.md`
  - `title.tex`
  - `abstract.tex`
  - `cover-letter.tex`
  - `submission-package.tex`
- Built PDFs for all three submission packages.
- Tightened `paper.tex` table widths and then cleaned up the LaTeX typography warnings as much as practical.
- Audited `paper.tex`, `supplementary.tex`, and `results/` for claim-to-artifact consistency.
- Narrowed wording that overreached into `held-out family evaluation` where the released evidence is actually bounded low-support-family transfer-stress.
- Removed external SOTA rows from the main comparison table and kept them as narrative context only, to avoid implying metric comparability.
- Added a more concrete implementation paragraph in the Method section tying Stage 2/3/4 claims to released scripts and artifacts.
- Fixed a supplementary source-text glitch in `\texttt{...}` markup.
- Added a second-round manuscript clarification pass covering task interface, inference-time conditioning, metric interpretation, and long-tail family balance.
- Added a compact supplementary family-balance table and updated figure-caption guidance to avoid reintroducing overstated held-out-family language.
- Synchronized the journal-wrapper abstracts and cover letters with the final manuscript scope and created a venue-priority submission checklist.

## Current status

- The repository root is better documented without changing any existing paper or result paths.
- The test suite is easier to extend because each test file now declares its purpose explicitly.
- The code path from raw source to result artifact is now documented explicitly in `CODEBASE_GUIDE.md`.
- The processed-record schema is more explicit in code and safer across multiple source adapters.
- `paper.pdf` builds successfully.
- `supplementary.pdf` builds successfully.
- Journal submission package PDFs build successfully.
- The paper’s table layout is narrower and more readable.

## Key files touched

- `README.md`
- `REPO_ASSET_GUIDE.md`
- `CODEBASE_GUIDE.md`
- `PROJECT_GUIDE.md`
- `scripts/README.md`
- `tests/README.md`
- `scripts/run_benchmark.py`
- `scripts/run_stage2_tuning.py`
- `scripts/run_stage3_method.py`
- `scripts/run_stage4_ablation.py`
- `tests/test_prepare_dataset.py`
- `tests/test_stage2_tuning.py`
- `tests/test_stage3_method.py`
- `tests/test_stage4_ablation.py`
- `src/polymimic/README.md`
- `scripts/prepare_dataset.py`
- `src/polymimic/data/glycoshape.py`
- `src/polymimic/data/constraints.py`
- `src/polymimic/models/baselines.py`
- `src/polymimic/models/constraint_method.py`
- `src/polymimic/eval/metrics.py`
- `src/polymimic/eval/benchmark.py`
- `data/README.md`
- `paper.tex`
- `supplementary.tex`
- `memory/experiment-memory.md`
- `figures/FIGURE_CAPTIONS.md`
- `submission-checklist.md`
- `Journal-of-Cheminformatics/*`
- `Bioinformatics-Advances/*`
- `BMC-Bioinformatics/*`
- `Journal-of-Cheminformatics/*`
- `Bioinformatics-Advances/*`
- `BMC-Bioinformatics/*`

## Notes

- The paper scope remains computational and structural/statistical mimicry only.
- The repository now has a cleaner publisher-facing data package plus journal-specific submission folders.
- Current manuscript risk is less about number mismatch and more about reviewer interpretation of evaluation scope and fairness of comparisons.
- Current priority after this pass is likely one more wording/polish cycle rather than structural rewrites.
- Current venue recommendation: `Bioinformatics Advances` first, `BMC Bioinformatics` second.
