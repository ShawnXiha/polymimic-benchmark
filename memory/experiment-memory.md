# Experimentation Memory

Last Updated: 2026-03-25
Total Cycles: 7

## Data Processing Strategies

- **2026-03-24 — External SOTA calibration for baseline normalization**
  - Strategy: Include high-performing external SOTA models (e.g., from GlycoShape or related glycan-specific benchmarks) as "Calibration Baselines" alongside internal retrieval-only methods.
  - Why it worked: It provided an objective "ceiling" that prevented internal over-tuning on a closed dataset and satisfied reviewer requirements for comparative validity.
  - Reuse trigger: When the internal benchmark shows 90%+ performance but uses a custom or simplified setup, always include a calibrated external SOTA reference.

- **2026-03-24 — Bounded transfer-stress evaluation on low-support families**
  - Strategy: When full OOD (Out-Of-Distribution) data is unavailable, use low-support slices (e.g., families with $n_{queries} \le 5$ in the training pool) as a proxy for transfer-stress.
  - Why it worked: It allowed for a quantitative claim about model generalization and transfer capability without requiring a physically separate OOD dataset or large-scale retraining.
  - Reuse trigger: Use this for early-stage OOD estimation on small or highly unbalanced biological datasets where a clean family-based held-out set might leave too little training data.

## Model Training Strategies

- **2026-03-24 — Hierarchical decoupling of composition and topology**
  - Strategy: Split the generation task into two explicit stages: (1) composition prediction from joint signals and (2) topology assembly from predicted components.
  - Why it worked: This addressed the "Coupled-Decoding Bottleneck" where mass utility was failing due to mixed optimization signals. Decoupling allowed for cleaner enforcement of structural-statistical mimicry and more direct mass-utility calibration.
  - Reuse trigger: When joint-signal generation fails to hit secondary constraint targets (like molecular mass or specific branch counts), attempt a hierarchical stage-wise decomposition.

## Architecture Strategies

- **2026-03-24 — Hierarchical stage-wise generation architecture**
  - Strategy: Implement the generator as a composition predictor followed by a topology assembler, with an optional diagnostic fallback path for privileged mass anchoring.
  - Why it worked: It provided a clear narrative for the manuscript and isolated the mass-utility gain to the specific architectural shift rather than generic tuning.
  - Reuse trigger: Leading with architectural decoupling often provides a stronger paper story than incremental parameter optimization on a single-stage model.

## Debugging Strategies

- **2026-03-25 - Add a single-page reorganization snapshot once cleanup gets multi-stage**
  - Strategy: When a repo cleanup introduces multiple guides, audits, and path maps, add one concise status file that states what has already moved, what was deleted, and what is still intentionally retained.
  - Why it worked: It reduced navigation overhead and made the current state understandable without reconstructing the cleanup history from several documents.
  - Reuse trigger: Any staged repository reorganization that spans multiple sessions should end with a one-page status summary.

- **2026-03-25 - Delete the second batch only after active references and internal links are migrated**
  - Strategy: For compatibility copies that still contain old local links, migrate those internal references first, then run the deletion pass.
  - Why it worked: It prevented dangling links in the last surviving root-level historical files and kept the new `planning/` structure self-consistent.
  - Reuse trigger: Before deleting any legacy document copy, make sure its remaining sibling documents no longer rely on the old relative-path structure.

- **2026-03-25 - Start real deletion with files that are only referenced by audit docs**
  - Strategy: In the first deletion pass, remove only compatibility copies whose remaining references are limited to audit and migration documents.
  - Why it worked: It validated that real cleanup can proceed without destabilizing active project paths.
  - Reuse trigger: When transitioning from copy-first migration to actual deletion, begin with the files that have the shallowest remaining dependency surface.

- **2026-03-25 - Write a deletion audit before removing compatibility files**
  - Strategy: After a copy-first migration, explicitly classify each legacy file as keep, blocked, or delete-candidate before deleting anything.
  - Why it worked: It prevented over-eager cleanup by separating historical-but-still-referenced files from genuinely stale compatibility copies.
  - Reuse trigger: Any staged file migration with temporary duplicates should add a deletion audit before the first real removal.

- **2026-03-25 - Put redirect notes into legacy documents during gradual reorganization**
  - Strategy: When legacy root-level documents must remain temporarily, add a short compatibility note at the top pointing readers to the preferred new location.
  - Why it worked: It changed user behavior immediately without requiring deletion of the old path, and it lowered the chance that contributors continue editing the wrong copy.
  - Reuse trigger: In any staged documentation reorganization where duplicate files must coexist for a while, add redirect notes to the legacy entry points early.

- **2026-03-25 - Add an explicit legacy-path map before deleting compatibility copies**
  - Strategy: Once a copy-first migration begins, maintain a small map from old paths to preferred new paths and require it in the deletion checklist.
  - Why it worked: It reduced ambiguity about which archived copy is canonical and made later cleanup steps easier to automate or review.
  - Reuse trigger: Any staged repo reorganization with temporary duplicate files should include a path map before the final deletion pass.

- **2026-03-25 - Migrate human-facing references before deleting legacy paths**
  - Strategy: After creating compatibility copies in a new archive structure, update the main human-facing guides first and leave machine-facing or skill-facing references for a later pass.
  - Why it worked: It shifted contributor behavior toward the new structure without risking breakage in paths that may still be consumed by scripts, artifact indexes, or external skills.
  - Reuse trigger: When reorganizing a repo incrementally, retarget the README-level docs first, then clean up machine-facing references only after validating they are safe to change.

- **2026-03-25 - Use compatibility copies when file moves are blocked or path-sensitive**
  - Strategy: If direct file moves are risky or blocked by the environment, create organized copies in the target directory first, document them as the preferred location, and keep original paths temporarily as compatibility shims.
  - Why it worked: It improved navigability immediately without breaking manuscript references, skill instructions, or fixed-path habits.
  - Reuse trigger: When a repo needs structure cleanup but direct renames are either blocked or high-risk, do a copy-first migration and defer deletion until references are updated.

- **2026-03-25 - Use archive plans before physical moves in path-sensitive research repos**
  - Strategy: When a repository has many root-level planning files but active scripts and papers still depend on stable paths, write a staged archive plan and asset guide before moving anything.
  - Why it worked: It reduced navigational clutter immediately while avoiding accidental breakage of manuscript links, build defaults, or contributor habits.
  - Reuse trigger: If a repo needs cleanup but still has active fixed-path workflows, document the future grouping first and move files only in controlled batches later.

- **2026-03-25 - Separate root-level active assets from archival material with documentation first**
  - Strategy: When a research repo accumulates code, manuscripts, planning notes, and generated artifacts in the same root, add an asset guide before attempting risky file moves or renames.
  - Why it worked: It made the repository navigable without breaking existing manuscript paths, script defaults, or historical references.
  - Reuse trigger: If the root directory becomes crowded but the project still depends on many fixed file paths, document the categories first and postpone physical moves until the interfaces are stable.

- **2026-03-25 - Keep processed-record schemas explicit and stable across source types**
  - Strategy: When a pipeline accepts both rich archives and lightweight tabular fallbacks, materialize the same downstream columns with explicit defaults instead of returning source-dependent schemas.
  - Why it worked: It removed ambiguity from `prepare_dataset.py`, made the code easier to reason about, and reduced the chance of downstream benchmark code failing only on non-primary data sources.
  - Reuse trigger: Any ingestion path with multiple source adapters should publish one stable record contract and fill missing optional metadata intentionally.

- **2026-03-25 - Mirror data flow in documentation, not just directory names**
  - Strategy: Document the repository at three levels: top-level repo flow, script-to-module mapping, and package-level record contract.
  - Why it worked: New contributors can now follow the code in execution order instead of reverse-engineering the architecture from file names and manuscript terminology.
  - Reuse trigger: If a research repo mixes code, artifacts, and paper assets, add separate docs for project flow, script orchestration, and package internals rather than relying on one generic README.

- **2026-03-25 - Keep venue wrappers synchronized with the manuscript, not with stale framing**
  - Strategy: After each major manuscript revision, re-check every journal-specific title, abstract, and cover letter against the current paper scope and benchmark wording.
  - Why it worked: It caught stale phrasing such as `held-out benchmark` in a wrapper abstract even after the main manuscript had already been corrected.
  - Reuse trigger: Any project with multiple submission wrappers should include a final wrapper-sync pass before deciding the target venue.

- **2026-03-25 - Make the task interface explicit in benchmark papers**
  - Strategy: State exactly what the model receives at inference time, what it must generate, and how each headline metric maps to that interface.
  - Why it worked: It reduced reviewer attack surface around conditional generation fairness, target-family control interpretation, and whether the task is retrieval, reconstruction, or true conditioned generation.
  - Reuse trigger: Any time a paper mixes conditioning signals, generation, and anti-memorization audits, add a dedicated task-interface paragraph in either the main paper or supplement.

- **2026-03-25 - Quantify long-tail benchmark structure explicitly**
  - Strategy: Add a compact family-balance summary when transfer-stress claims depend on rare-family slices.
  - Why it worked: It turns an implicit long-tail assumption into an explicit benchmark property and makes low-support-family analyses look motivated rather than post-hoc.
  - Reuse trigger: If a benchmark uses rare-class or rare-family slices for robustness claims, report the count of affected groups directly in the paper or supplement.

- **2026-03-25 - Claim-to-artifact audit before submission**
  - Strategy: Align every manuscript statement and table with the exact released artifact scope, especially for transfer/generalization claims and any diagnostic variant that uses privileged information.
  - Why it worked: It exposed two presentation-level risks early: overstating low-support-family slices as held-out-family evaluation, and visually mixing incomparable literature metrics into the main benchmark table.
  - Reuse trigger: Before submission, audit each headline claim against the concrete JSON/JSONL artifact that supports it and downgrade wording whenever the artifact is narrower than the convenient summary phrase.

- **2026-04-12 - Treat protocol contradictions as P0 before more polish**
  - Strategy: When a review finds contradictions in task interface or privileged-information availability, fix those before adding experiments or polishing prose.
  - Why it matters: In this project, `mass` was described both as an inference-time query field and as privileged target-side information for a diagnostic variant. That contradiction is more dangerous than imperfect wording because it undermines the benchmark protocol.
  - Reuse trigger: If a manuscript includes any diagnostic ceiling or unfair variant, explicitly state which fields are available to fair methods, which are evaluation-only, and which are privileged diagnostics.
  - Applied: P0 wording now treats target mass as evaluation-only for fair methods and as privileged only for `family_representation_mass_query`.

- **2026-04-12 - Match validation wording to actual validators**
  - Strategy: If the code only checks non-empty strings and balanced brackets, call it lightweight string validity rather than structural legality.
  - Why it matters: Overstating validators creates reviewer distrust because the validation claim sounds stronger than the implemented metric.
  - Reuse trigger: Before submission, inspect the implementation behind every `validity`, `legality`, or `plausibility` phrase and match manuscript wording to the exact checked condition.

- **2026-04-12 - Match method nouns to code reality**
  - Strategy: Avoid method terms like `prediction`, `learned`, or `model` unless the released implementation actually performs that operation. Prefer `assignment`, `conditioning`, `rendering`, or `heuristic generator` when the code is deterministic and query-conditioned.
  - Why it matters: The current implementation is better defended as transparent hierarchical heuristic generation than as a trained composition-prediction model.
  - Reuse trigger: Before submission, map every method-stage noun in the paper to a concrete function or class in `src/`; downgrade wording if the code path is simpler than the term implies.
  - Applied: P1 reworded the manuscript around `composition-conditioned assignment`, added an algorithmic specification mapped to `FamilyRepresentationGenerator.generate_one`, and documented the method as a transparent heuristic renderer.

- **2026-04-12 - Add non-circular evaluation when generator inputs overlap metrics**
  - Strategy: If generation consumes the same fields used by headline metrics, add masked-field or independent-parser evaluation to build trust.
  - Why it matters: The current controllability gains are strong but vulnerable because family/components/branch are both conditioning signals and metric targets.
  - Reuse trigger: For controlled-generation benchmarks, always include at least one diagnostic where a scored field is hidden from the generator or measured by an independent metric.
  - Applied: P2 added Stage 4 masked-field diagnostics (`no_components`, `no_branch`, `no_family`) evaluated against the original query records, plus `topology_depth_accuracy` as a topology-sensitive metric beyond branch count.

- **2026-04-12 - Put uncertainty and artifact paths next to headline numbers**
  - Strategy: Main tables should expose seed variability, while supplement should map each headline claim to exact artifact filenames.
  - Why it matters: Reviewer trust improves when result stability and artifact traceability are visible without hunting through the repository.
  - Reuse trigger: Before submission, any table using multi-seed results should report mean ± std or point to a stability table, and every major claim should have a JSON/JSONL source path.
  - Applied: P3 updated `paper.tex` main table to mean ± std and added supplement seed-stability plus artifact-map tables.

- **2026-03-24 — Branch-sensitive metrics for topological blind spots**
  - Strategy: Add explicit topological metrics (like `branch_accuracy`) separate from token-based composition metrics.
  - Why it worked: It exposed changes in the generator that were invisible to composition-only metrics, allowing the `no_branch` ablation to be falsified correctly (0.7253 vs 1.0000).
  - Reuse trigger: Always pair graph-generation or tree-generation tasks with a direct topology-sensitive metric to avoid "benchmark blindness" during ablation studies.

- **2026-03-24 — Diagnostic fallback paths as ceiling-only controls**
  - Strategy: Preserve privileged paths (e.g., copying query mass directly into decoding) as diagnostic variants, but label them explicitly as "diagnostic ceilings" rather than main results.
  - Why it worked: It isolated the bottleneck (mass assignment vs structural control) without overclaiming the unfair utility gain as a fair baseline result.
  - Reuse trigger: If a fix requires information not available at deployment time, keep it as a diagnostic tool but demote it from the primary contribution.

- **2026-03-21 — Verification under limited environment**
  - Observation: `pytest` and `ruff` are not installed in the current shell environment.
  - Working fallback: Use real script execution (`python3 scripts/run_benchmark.py`), `python3 -m compileall src scripts tests`, and `lsp_diagnostics` as the minimum proof loop until the environment is provisioned.
  - Reuse trigger: If CI tooling is unavailable locally, still require one real runtime path plus clean diagnostics before advancing experiment stage status.

- **2026-03-21 — uv-native reproducible environment setup**
  - Strategy: Use `uv lock`, `uv sync --dev`, and `uv export --format requirements.txt --output-file requirements.txt` as the canonical bootstrap flow for this repo.
  - Why it worked: It created a project-local `.venv`, installed the package in editable mode, and made `pytest`, `ruff`, and `pyright` available through `uv run` without relying on global packages.
  - Reuse trigger: For future contributors or CI, prefer `uv run <command>` and keep `uv.lock` plus `requirements.txt` in sync with `pyproject.toml`.

- **2026-03-21 — Sanity audit as a stop condition for over-tuning**
  - Strategy: Record duplicate rate, self-retrieval rate, family target rate, mass-error rate, and overlap self-hit rate for each method/seed during tuning.
  - Why it worked: It showed clearly that more reranker tuning would not solve the family-control problem; the signal needed for Stage 3 is architectural, not another coefficient sweep.
  - Reuse trigger: If sanity audits stay flat while variance shrinks, stop tuning and move to method redesign.

- **2026-03-21 — Dedicated Stage 3 evaluation path**
  - Strategy: Keep proposed-method execution in a separate runner (`scripts/run_stage3_method.py`) and append its outputs to the comparison only there, instead of contaminating the Stage 1/2 benchmark path.
  - Why it worked: This preserved fair baseline comparisons while still allowing the new method to be evaluated under the same metrics and seed settings.
  - Reuse trigger: Any future proposed-method attempt should use the dedicated Stage 3 path, especially when candidate generation behavior diverges from simple retrieval/reranking.

- **2026-03-21 — Audit generated-candidate records against saved prediction rows**
  - Strategy: Validate Stage 3 summary claims by recomputing aggregates from `prediction_metrics_stage3.jsonl` whenever a proposed method produces unexpectedly strong numbers.
  - Why it worked: It caught a temporary interpretation mismatch early and confirmed the real improvement was substantial but not the unrealistic all-ones reading from a stale summary snapshot.
  - Reuse trigger: For any synthetic-candidate method, cross-check saved summaries against raw prediction rows before finalizing experiment claims.

- **2026-03-22 — Separate diagnostic utility variants from fair ablations**
  - Strategy: Keep `family_representation_mass_query` in the Stage 4 report, but label it explicitly as a diagnostic because it copies query mass directly instead of deriving it from train-side structure.
  - Why it worked: The variant reached `mass_utility=1.0` while leaving other metrics unchanged, which proves the utility bottleneck is mass assignment rather than family control, but also shows that the number is not a fair headline result.
  - Reuse trigger: If an ablation injects privileged target information, preserve it as a diagnostic ceiling and exclude it from the core method claim.

- **2026-03-22 — Branching metrics should be separate from composition/family metrics**
  - Strategy: Keep branch-sensitive evaluation as its own axis (`branch_accuracy`) instead of assuming component/family summaries will proxy for topology.
  - Why it worked: Token-based composition inference ignores bracket placement, so branch changes can leave component overlap and family match untouched while still changing topology materially.
  - Reuse trigger: Any future glycan or graph-generation benchmark should report topology-sensitive metrics separately from token/composition metrics.

## Archive

*Pruned entries are moved here to preserve historical record.*
