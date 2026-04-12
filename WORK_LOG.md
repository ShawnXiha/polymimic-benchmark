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

## 2026-04-12 - Systematic review converted into executable improvement plan

Performed a combined `paper-review`, `peer-review`, and `code-review` pass over the manuscript, supplement, README, code structure, scripts, tests, and result artifacts.

Key review outcome:

- Current recommendation is `REQUEST CHANGES` before treating the project as submission-ready.
- Strongest defensible framing is `reproducible benchmark/resource + transparent hierarchical heuristic case study`.
- Highest-priority risks are protocol/claim consistency, especially mass availability, split wording, validation strength, and the gap between `composition prediction` language and current deterministic heuristic code.
- Created `IMPROVEMENT_PLAN.md` with executable P0-P5 work packages, file scopes, acceptance criteria, and recommended execution order.

Verification notes:

- AST parsing succeeded for all Python files under `src/`, `scripts/`, and `tests`.
- Direct `pytest`, `ruff`, and `uv` commands were unavailable in the current shell PATH.
- `python -m pytest` without installation failed because `polymimic` was not importable.
- With `PYTHONPATH=src`, 8 tests passed and 4 were blocked by Windows temporary-directory permission errors rather than assertion failures.
- `python -m compileall` was blocked by existing `__pycache__` write-permission issues.

Observed but not modified:

- Working tree currently shows `paper.pdf` deleted and `polymimic-benchmark.pdf` untracked.
- `.omx/` is untracked.

## 2026-04-12 - Completed P0 protocol and claim-consistency edits

Executed the P0 work package from `IMPROVEMENT_PLAN.md`.

Changes made:

- Clarified that target/query mass is not a fair inference-time conditioning input for the main generator.
- Kept `family_representation_mass_query` as a privileged diagnostic ceiling.
- Rewrote task-interface text in the main manuscript, supplement, and README to distinguish fair conditioning fields from evaluation-only mass.
- Replaced over-strong `structural-legality validation` language with `lightweight string-validity` wording that matches the current `validity_score` implementation.
- Corrected the split protocol description from `sample-level` to script-generated, family-partitioned artifacts with disjoint train/validation/test family labels.

Files updated:

- `paper.tex`
- `supplementary.tex`
- `README.md`
- `IMPROVEMENT_PLAN.md`

Not addressed in this P0 pass:

- Broader `composition prediction` vs heuristic assignment language remains a P1 item.
- Current PDF working-tree state remains unresolved (`paper.pdf` deleted; `polymimic-benchmark.pdf` untracked).

## 2026-04-12 - Completed P1 method-claim alignment

Executed the conservative P1 route from `IMPROVEMENT_PLAN.md`.

Changes made:

- Reworded the manuscript from `composition prediction` toward `composition-conditioned assignment`.
- Clarified that the released `family_representation` implementation is a transparent heuristic renderer, not a trained composition-prediction model.
- Added a main-paper `Algorithmic Specification` subsection that maps directly to `FamilyRepresentationGenerator.generate_one`.
- Added a supplementary `Algorithmic Mapping to Code` section.
- Updated `src/polymimic/README.md` so package-level documentation matches the manuscript claim boundary.

Files updated:

- `paper.tex`
- `supplementary.tex`
- `src/polymimic/README.md`
- `IMPROVEMENT_PLAN.md`

Not addressed in this P1 pass:

- Non-circular masked-field evaluation remains a P2 item.
- Seed-variability presentation remains a P3 item.
- Public repository cleanup/PDF state remains P4.

## 2026-04-12 - Completed P2 masked-field and topology diagnostics

Executed the P2 work package from `IMPROVEMENT_PLAN.md`.

Code changes:

- Added `topology_depth` and `topology_depth_accuracy` to `src/polymimic/eval/metrics.py`.
- Threaded `topology_depth_accuracy` through prediction metrics, method summaries, family summaries, sanity audits, stability summaries, and method comparisons.
- Added `mask_query_records` and Stage 4 masked-field diagnostics in `src/polymimic/eval/benchmark.py`.
- Stage 4 now writes:
  - `results/stage4_ablation/masked_field_prediction_metrics_stage4.jsonl`
  - `results/stage4_ablation/masked_field_seed_summary_stage4.jsonl`
  - `results/stage4_ablation/masked_field_stability_summary_stage4.jsonl`
  - `results/stage4_ablation/masked_field_comparison_stage4.jsonl`
- Updated `tests/test_stage4_ablation.py` with non-temp tests for masking and topology-depth accuracy plus artifact expectations.

Manuscript/documentation changes:

- Added masked-field diagnostic interpretation to `paper.tex`.
- Added a supplementary masked-field diagnostic section.
- Added masked-field comparison artifact to `README.md`.
- Updated `data/results/stage_summary.json` with topology-depth and masked-field summaries.

Key P2 diagnostic values:

- Full `family_representation`: `topology_depth_accuracy = 0.9615`.
- No-branch ablation: `topology_depth_accuracy = 0.8379`.
- Mask no components: `constraint_satisfaction = 0.4957` versus full `0.8690`.
- Mask no branch: `branch_accuracy = 0.7059`, `topology_depth_accuracy = 0.7427`.
- Mask no family: `target_family = 0.0000` versus full `0.6978`.

Verification:

- Ran Stage 4 on a small temporary dataset and confirmed all masked-field artifacts were written.
- Re-ran full `scripts/run_stage4_ablation.py` against canonical processed data and refreshed Stage 4 outputs.
- Ran five targeted non-`tmp_path` tests successfully under `PYTHONPATH=src`; full pytest remains limited by the local Windows temp-directory permission issue.
- AST parsing still succeeds for Python source/test files.

Not addressed in this P2 pass:

- Main/supplement seed-variability presentation remains P3.
- Public repository cleanup/PDF state remains P4.

## 2026-04-12 - Completed P3 seed-variability and artifact-traceability presentation

Executed the P3 work package from `IMPROVEMENT_PLAN.md`.

Changes made:

- Updated the main benchmark table in `paper.tex` to report mean `\pm` standard deviation over seeds `(7,13,29)`.
- Updated the main results prose to include uncertainty for the key `constraint_satisfaction`, `target_family`, `novelty`, and `diversity` claims.
- Added `supplementary.tex` Table `tab:supp-seed-stability` with key seed-stability metrics for `constraint_aware` and `family_representation`.
- Added `supplementary.tex` Table `tab:supp-artifact-map` mapping headline claims to exact JSON/JSONL source artifacts.
- Updated the evidence bridge caption to point readers to the supplementary artifact map.

Key seed-stability values now exposed:

- `constraint_aware`: constraint satisfaction `0.6056 ± 0.0010`, mass utility `0.0946 ± 0.0028`.
- `family_representation`: constraint satisfaction `0.8690 ± 0.0000`, target family `0.6978 ± 0.0000`, branch accuracy `1.0000 ± 0.0000`, topology-depth accuracy `0.9615 ± 0.0000`.

Not addressed in this P3 pass:

- Public repository cleanup/PDF state remains P4.
