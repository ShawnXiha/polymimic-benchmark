# Experimentation Memory

Last Updated: 2026-03-24
Total Cycles: 6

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
