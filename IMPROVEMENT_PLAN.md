# Improvement Plan

Date: 2026-04-12

Scope: manuscript story, method claims, benchmark protocol, repository structure, and code/reproducibility readiness.

This plan converts the systematic `paper-review`, `peer-review`, and `code-review` findings into executable work packages. The current recommended decision is `REQUEST CHANGES` before submission or public promotion as a method paper.

## Current Positioning

The strongest defensible framing is:

> A reproducible benchmark/resource and transparent hierarchical heuristic case study for constraint-aware polysaccharide-inspired candidate generation.

The current manuscript is weaker if framed as:

> A general trained generative model or independently predictive composition-to-topology method.

The improvement strategy is therefore either to downgrade claims to match the current code, or to add new method/evaluation work that justifies the stronger claims.

## P0: Fix Protocol and Claim Consistency

Goal: remove contradictions that could trigger immediate reviewer rejection.

Status: completed on 2026-04-12 for manuscript/README wording. Remaining stronger method-language cleanup is tracked under P1.

### P0.1 Clarify `mass` Availability

Status: completed.

Problem:

- `paper.tex` and `README.md` currently imply query-side `mass` is available at inference time.
- The manuscript also describes `family_representation_mass_query` as a privileged diagnostic that uses target-side mass unavailable at runtime.

Files:

- `paper.tex`
- `supplementary.tex`
- `README.md`
- `src/polymimic/models/constraint_method.py`
- `src/polymimic/eval/metrics.py`

Decision to make:

- Option A: `mass` is not a fair inference-time conditioning signal. Treat it only as an evaluation target and privileged diagnostic ceiling.
- Option B: `mass` is a fair conditioning signal. Then the diagnostic wording is wrong and should be removed.

Recommended action:

- Use Option A for a safer paper.
- Rewrite task-interface text so fair generators receive family/components/branch/length/motifs but not target mass.
- Keep `family_representation_mass_query` explicitly as a ceiling-only diagnostic.

Acceptance criteria:

- No place in the manuscript or README says fair inference exposes target mass.
- The diagnostic variant is consistently labeled as privileged.
- `mass_utility` is described as an evaluation/secondary utility metric, not as a main controllability target.

### P0.2 Align Split Protocol Wording

Status: completed.

Problem:

- `supplementary.tex` says the split protocol is sample-level.
- `scripts/prepare_dataset.py` creates coarse family-based train/validation/test splits.

Files:

- `supplementary.tex`
- `paper.tex`
- `scripts/prepare_dataset.py`
- `data/processed/dataset_metadata.json`
- `README.md`

Recommended action:

- State the actual split behavior precisely.
- If current released artifacts use a different historical split than the current script, document that explicitly and add a reproducibility note.

Acceptance criteria:

- Manuscript, supplement, README, and code agree on whether the split is sample-level, family-level, or artifact-fixed historical split.
- Low-support-family slices remain described as transfer-stress summaries, not full OOD retraining.

### P0.3 Reword Structural Validation

Status: completed.

Problem:

- The paper says generated candidates pass deterministic structural-legality validation.
- Current `validity_score` only checks non-empty strings and balanced square brackets.

Files:

- `paper.tex`
- `supplementary.tex`
- `src/polymimic/eval/metrics.py`

Recommended action:

- Short-term: rename/reword as lightweight string-validity or syntax-plausibility check.
- Longer-term: add a stricter glycan parser/validator if the paper needs stronger structural-legality language.

Acceptance criteria:

- The manuscript does not overstate current validation.
- Metric name/caption makes clear what is actually checked.

## P1: Resolve Method-Claim vs Code-Implementation Gap

Goal: make the method contribution credible and reproducible.

Status: completed on 2026-04-12 for the conservative route. The paper now describes the released implementation as a transparent heuristic generator with composition-conditioned assignment rather than a trained composition-prediction model. Stronger method work remains optional future work.

### P1.1 Downgrade or Implement Composition Prediction

Status: completed via downgrade/rewording.

Problem:

- The manuscript says the method predicts composition before topology assembly.
- The code primarily uses query/family-derived components and renders a candidate string.

Files:

- `paper.tex`
- `supplementary.tex`
- `src/polymimic/models/constraint_method.py`
- `src/polymimic/README.md`
- `CODEBASE_GUIDE.md`

Recommended short-term action:

- Reword `composition prediction` to `composition-conditioned assignment` or `composition feature assignment`.
- Describe the method as transparent heuristic generation rather than learned prediction.

Optional stronger action:

- Implement a genuine composition predictor trained from train records.
- Add tests and ablations for predictor quality.

Acceptance criteria:

- A reader can map every method sentence to a concrete code path.
- No method term implies a trained model unless one exists.

### P1.2 Add Pseudocode or Algorithm Block

Status: completed.

Problem:

- The method is now understandable but still spread across prose and code.

Files:

- `paper.tex`
- `supplementary.tex`

Recommended action:

- Add a compact algorithm block:
  1. read query conditioning fields
  2. derive/assign target components
  3. select/reference family tokens
  4. render branch-aware candidate
  5. evaluate and aggregate

Acceptance criteria:

- The algorithm block matches `FamilyRepresentationGenerator.generate_one`.
- It separates fair method steps from diagnostic mass-query steps.

## P2: Add Non-Circular Evaluation

Goal: reduce the strongest methodological attack that generation and evaluation share the same signals.

Status: completed on 2026-04-12. Stage 4 now writes masked-field diagnostic artifacts and reports `topology_depth_accuracy` as an additional topology-sensitive metric.

### P2.1 Add Masked-Field Evaluation

Status: completed.

Problem:

- The final generator receives the same family/component/branch fields that headline metrics score.

Files:

- `src/polymimic/models/constraint_method.py`
- `src/polymimic/eval/benchmark.py`
- `src/polymimic/eval/metrics.py`
- `scripts/run_stage4_ablation.py`
- `tests/test_stage4_ablation.py`
- `paper.tex`
- `supplementary.tex`

Recommended action:

- Add a masked-field stress test where one or more fields are hidden from the generator but still evaluated.
- Minimum useful masks:
  - no query components
  - no branch count
  - no family label

Acceptance criteria:

- New artifact reports masked-field metrics.
- Main paper uses this as a trust-building diagnostic, not as a headline performance claim.

### P2.2 Add Independent Topology Check

Status: completed.

Problem:

- Branch accuracy is useful but narrow.

Recommended action:

- Add one additional topology-sensitive metric beyond bracket count, such as rendered depth, number of leaves, or token path diversity.

Acceptance criteria:

- Stage 4 ablations show at least one topology-sensitive readout beyond `branch_accuracy`.
- Supplement explains why the metric is independent of composition overlap.

## P3: Improve Statistical and Artifact Presentation

Goal: make results look reviewer-ready rather than exploratory.

Status: completed on 2026-04-12. Main table now reports mean ± standard deviation, the supplement includes a seed-stability table, and exact artifact filenames are mapped in the supplement.

### P3.1 Report Seed Variability

Status: completed.

Problem:

- The manuscript says main comparisons are across three seeds, but main tables mostly show single values.

Files:

- `paper.tex`
- `supplementary.tex`
- `results/stage3_method/stability_summary_stage3.jsonl`
- `results/stage4_ablation/stability_summary_stage4.jsonl`

Recommended action:

- Add `mean ± std` for key metrics or add a supplementary seed/stability table.

Acceptance criteria:

- The main paper or supplement makes seed variability visible for constraint satisfaction, target family, mass utility, and branch accuracy.

### P3.2 Normalize Artifact Links

Status: completed.

Problem:

- Evidence bridge table names artifacts informally.

Recommended action:

- Add exact artifact filenames in supplement or table footnote.

Acceptance criteria:

- Every headline number can be traced to a concrete JSON/JSONL path.

## P4: Clean Public Repository

Goal: make the GitHub repo look like a publishable research artifact.

### P4.1 Resolve PDF State

Problem:

- Current working tree shows tracked `paper.pdf` deleted and untracked `polymimic-benchmark.pdf` added.

Recommended action:

- Decide whether the public canonical PDF is `paper.pdf` or `polymimic-benchmark.pdf`.
- Restore or rename intentionally.

Acceptance criteria:

- `git status --short` has no accidental PDF deletion/addition.
- README links match the chosen canonical PDF naming.

### P4.2 Remove Tracked Generated Backups

Problem:

- `.gitignore` ignores `.bak*`, but many `paper.bak*` and `supplementary.bak*` files are already tracked.

Recommended action:

- Move archival backups to `planning/legacy-notes/` if needed, or remove from git index.

Acceptance criteria:

- `git ls-files 'paper.bak*' 'supplementary.bak*'` returns no active tracked backup files.

### P4.3 Remove Tracked Packaging Metadata

Problem:

- `src/polymimic.egg-info/` is generated metadata and is tracked.

Recommended action:

- Remove `src/polymimic.egg-info/` from version control and add an explicit `.gitignore` rule.

Acceptance criteria:

- `git ls-files 'src/polymimic.egg-info/*'` returns empty.

### P4.4 Make Verification Commands Portable

Problem:

- `pytest`, `ruff`, and `uv` are not available in the current shell PATH.
- `python -m pytest` requires installed package or `PYTHONPATH=src`.
- Current Windows temp permissions block tests that use `tmp_path`.

Recommended action:

- Add a `CONTRIBUTING.md` or README troubleshooting section:
  - `pip install -r requirements.txt`
  - `python -m pytest`
  - fallback: `$env:PYTHONPATH='src'; python -m pytest`
  - Windows temp-dir workaround if needed.
- Add CI to validate on a clean Linux runner.

Acceptance criteria:

- GitHub Actions or documented clean-env commands pass outside this local shell.

## P5: Final Story Polish

Goal: align title, abstract, and contribution statements with the defensible scope.

Recommended story:

- Lead with benchmark/resource and transparent hierarchical heuristic.
- Keep controllability as the strongest result.
- Treat utility calibration and biological efficacy as explicit limitations.

Acceptance criteria:

- Abstract contains no unsupported implication of learned generative modeling.
- Introduction does not imply biological or deployment utility.
- Conclusion reinforces benchmark/resource value rather than overclaiming method generality.

## Execution Order

1. P0.1 mass availability
2. P0.2 split protocol
3. P0.3 validation wording
4. P1.1 method-claim wording
5. P1.2 algorithm block
6. P3.1 seed variability table
7. P4.1 PDF state
8. P4.2 backup cleanup
9. P4.3 egg-info cleanup
10. P4.4 CI or clean verification instructions
11. P2.1 masked-field evaluation
12. P2.2 topology metric
13. P5 final story polish

## Verification Notes From Review

- AST parse succeeded for 24 Python files under `src/`, `scripts/`, and `tests/`.
- `pytest` and `ruff` were not directly available as shell commands.
- `python -m pytest` failed without package installation because `polymimic` was not importable.
- With `PYTHONPATH=src`, 8 tests passed and 4 errored due to Windows temporary-directory permission handling, not assertion failures.
- `python -m compileall` was blocked by `__pycache__` write-permission errors.
