# Polysaccharide Revision Plan

## TL;DR
> Repair the paper around its weakest point: Mass Utility. The main story will be hierarchical decoupling, supported by stronger baselines, OOD/few-shot evaluation, computational validation, and a submission cleanup pass.
>
> **Deliverables**:
> - Revised generation method centered on hierarchical decoupling
> - Mass-aware constrained decoding fallback/ablation
> - Stronger generative baselines and fairer benchmark protocol
> - Expanded evaluation: OOD/few-shot, computational chemistry checks, case studies
> - Cleaned manuscript and submission-ready artifacts
>
> **Estimated Effort**: Medium
> **Parallel Execution**: YES - 2 waves + final cleanup
> **Critical Path**: hierarchical decoupling → benchmark upgrades → revised results → manuscript cleanup

---

## Context

### Original Request
The paper critiques a polysaccharide-inspired candidate generation manuscript that has a severe Mass Utility weakness, weak baselines, small data, limited evaluation, and draft residue. The user wants a revision plan aimed at an ICLR/NeurIPS-level resubmission.

### Interview Summary
**Key Discussions**:
- Main revision goal: improve Mass Utility and strengthen evaluation.
- Main method story: hierarchical decoupling.
- Validation scope: computational only, no wet-lab execution.

**Research Findings**:
- The current trade-off is severe: Mass Utility is the clearest reviewer concern.
- A revision that only adds text is unlikely to satisfy top-tier reviewers.
- The strongest narrative is to make the model explicitly separate composition control from topology assembly, then prove it under harder evaluation.

### Metis Review
**Identified Gaps** (addressed):
- Need explicit guardrail against scope creep into wet-lab claims → limited to computational checks.
- Need clearer acceptance criteria for a convincing revision → added task-level QA and evidence requirements.
- Need to avoid overcommitting to RL as the main fix → RL kept as a supporting/ablation path.

---

## Work Objectives

### Core Objective
Revise the manuscript so the main contribution is a credible, reviewer-persuasive fix for Mass Utility, backed by stronger baselines and more demanding evaluation.

### Concrete Deliverables
- Revised method section with hierarchical decoupling as the main architecture story
- Fallback mass-aware constrained decoding path as an ablation/control
- Benchmark expansion with stronger generative comparators
- OOD / few-shot / small-data generalization evaluation
- Computational validation and qualitative case studies
- Clean submission-ready manuscript without draft residue

### Definition of Done
- [ ] Main results include improved Mass Utility versus the current baseline story
- [ ] Stronger baselines are included and discussed fairly
- [x] OOD / few-shot evaluation is reported
- [ ] Computational validation figures/tables are added
- [ ] Manuscript contains no visible draft residue or placeholder text

### Must Have
- A clear architectural fix for Mass Utility, not just a discussion of the limitation
- Benchmarks that are harder and more credible than the current setup
- Evidence that the method is more than interpolation on a tiny dataset

### Must NOT Have (Guardrails)
- No wet-lab claims or experimental validation not actually performed
- No “we note the limitation” without an actual mitigation or ablation
- No baselines that are obviously weaker than the method under review
- No unresolved TODOs, placeholder captions, or draft text in the final manuscript

---

## Verification Strategy (MANDATORY)

> **ZERO HUMAN INTERVENTION** — ALL verification is agent-executed.

### Test Decision
- **Infrastructure exists**: YES
- **Automated tests**: Tests-after
- **Framework**: existing repo scripts/benchmarks
- **If TDD**: not used here; revise first, then verify

### QA Policy
Every task MUST include agent-executed QA scenarios.
Evidence saved to `.sisyphus/evidence/task-{N}-{scenario-slug}.{ext}`.

- **Manuscript / benchmark tasks**: run repo commands, regenerate outputs, inspect figures/tables, and check file diffs.
- **Validation tasks**: run computational checks and record outputs.
- **Cleanup tasks**: verify placeholder text and draft residue are absent.

---

## Execution Strategy

### Parallel Execution Waves

Wave 1 (foundation + benchmark setup):
1. Hierarchical decoupling method framing
2. Mass-aware constrained decoding fallback
3. Stronger baseline selection and integration
4. Evaluation protocol expansion for OOD / few-shot

Wave 2 (evidence + manuscript):
5. Computational validation checks
6. Qualitative case studies and failure analysis
7. Manuscript cleanup and draft residue removal

Wave FINAL:
8. End-to-end verification of claims, figures, tables, and submission readiness

### Dependency Matrix
- 1: none → 5, 6, 7
- 2: none → 5, 6, 7
- 3: none → 5, 7
- 4: none → 5, 6, 7
- 5: 1, 2, 4 → 8
- 6: 1, 4 → 8
- 7: 1, 2, 3, 4 → 8
- 8: all prior tasks

### Agent Dispatch Summary
- Method architecture tasks: `deep` or `unspecified-high`
- Benchmark and evaluation tasks: `unspecified-high`
- Cleanup and manuscript tasks: `quick` or `writing`

---

## TODOs

- [x] 1. [Main method] Reframe the model around hierarchical decoupling to fix Mass Utility — expect a clear architecture contribution

  **What to do**:
  - Separate composition prediction from topology assembly in the revision narrative.
  - Define exactly how the decoupling addresses the Mass Utility failure.
  - Prepare the revised method description and supporting diagrams.

  **Must NOT do**:
  - Do not present the original model as sufficient without a structural change.
  - Do not promise physical validity beyond the evidence.

  **Recommended Agent Profile**:
  - **Category**: `deep`
    - Reason: This is a core algorithmic redesign with publication-level implications.
  - **Skills**: [`research-ideation`, `paper-writing`]
    - `research-ideation`: needed to sharpen the problem/solution framing.
    - `paper-writing`: needed to turn the idea into reviewer-ready method prose.
  - **Skills Evaluated but Omitted**:
    - `idea-tournament`: not needed yet because the main direction is already chosen.

  **Parallelization**:
  - **Can Run In Parallel**: YES
  - **Parallel Group**: Wave 1
  - **Blocks**: Tasks 5, 6, 7, 8
  - **Blocked By**: None

  **References**:
  - `paper-plan.md` - existing paper planning context and narrative.
  - `story-design.md` - current story framing structure.
  - `method-overview-placeholder.tex` - ensure the new method replaces placeholder content.

  **Acceptance Criteria**:
  - [ ] Method section explicitly separates composition and topology.
  - [ ] The Mass Utility failure is addressed as the central design motivation.
  - [ ] A revised figure or schematic exists for the new method.

  **QA Scenarios (MANDATORY — task is INCOMPLETE without these):**

  ```
  Scenario: Main method story is coherent
    Tool: Bash
    Preconditions: revised manuscript draft exists
    Steps:
      1. Inspect the method section and schematic text.
      2. Verify composition and topology are treated as separate subproblems.
      3. Confirm Mass Utility is named as the direct motivation.
    Expected Result: the method narrative reads as a single coherent architectural fix.
    Evidence: .sisyphus/evidence/task-1-method-story.md

  Scenario: No hidden claim creep
    Tool: Bash
    Preconditions: revised manuscript draft exists
    Steps:
      1. Search the draft for claims of wet-lab validation or biological efficacy.
      2. Confirm any such claims are absent or clearly labeled future work.
    Expected Result: no unsupported claims beyond computational evidence.
    Evidence: .sisyphus/evidence/task-1-no-claim-creep.md
  ```

- [x] 2. [Fallback path] Add mass-aware constrained decoding as a supporting ablation — expect a low-risk control path

  **What to do**:
  - Specify a decoding-time strategy that penalizes mass mismatch.
  - Position it as a fallback, control, or ablation rather than the main claim.
  - Define when it should help and where it may fail.

  **Must NOT do**:
  - Do not let the fallback become the primary story.
  - Do not claim it solves topology by itself.

  **Recommended Agent Profile**:
  - **Category**: `unspecified-high`
    - Reason: Strongly technical but supportive to the main architecture.
  - **Skills**: [`paper-writing`, `research-ideation`]
    - `paper-writing`: needed for precise limitation/ablation language.
    - `research-ideation`: needed to position the fallback in the literature.
  - **Skills Evaluated but Omitted**:
    - `tdd-workflow`: not relevant because this is a manuscript/benchmark revision task.

  **Parallelization**:
  - **Can Run In Parallel**: YES
  - **Parallel Group**: Wave 1
  - **Blocks**: Tasks 5, 6, 7, 8
  - **Blocked By**: None

  **References**:
  - `experiment-plan.md` - shows how fallback experiments were structured previously.
  - `stage3_method_generation/trajectory.md` - prior method evolution notes.
  - `stage4_ablation_generation/trajectory.md` - prior ablation framing.

  **Acceptance Criteria**:
  - [ ] A mass-aware decoding variant is described clearly.
  - [ ] It is explicitly labeled as supporting evidence or ablation.
  - [ ] Failure modes are documented.

  **QA Scenarios (MANDATORY — task is INCOMPLETE without these):**

  ```
  Scenario: Fallback path is clearly demoted
    Tool: Bash
    Preconditions: revised draft exists
    Steps:
      1. Read the abstract and method summary.
      2. Confirm the fallback path is not presented as the main contribution.
    Expected Result: the fallback is clearly secondary.
    Evidence: .sisyphus/evidence/task-2-fallback-position.md

  Scenario: Fallback has a concrete failure mode
    Tool: Bash
    Preconditions: revised draft exists
    Steps:
      1. Inspect the ablation section.
      2. Verify at least one clear limitation is stated.
    Expected Result: the fallback is treated honestly, not oversold.
    Evidence: .sisyphus/evidence/task-2-fallback-failure.md
  ```

- [x] 3. [Benchmarking] Upgrade baselines to include stronger generative comparators — expect a fairer benchmark

  **What to do**:
  - Identify 1-2 stronger generative baselines that better reflect current SOTA.
  - Explain how they map onto the polysaccharide task.
  - Reframe the benchmark so it is no longer dominated by weak retrieval/rule baselines.

  **Must NOT do**:
  - Do not compare only against easy baselines.
  - Do not include a baseline without explaining adaptation.

  **Recommended Agent Profile**:
  - **Category**: `unspecified-high`
    - Reason: Baseline benchmarking is technical and critical for reviewer trust.
  - **Skills**: [`research-ideation`, `paper-writing`]
    - `research-ideation`: needed to find defensible comparison points.
    - `paper-writing`: needed to present the benchmark honestly.
  - **Skills Evaluated but Omitted**:
    - `search-first`: not required because the benchmark context is already known.

  **Parallelization**:
  - **Can Run In Parallel**: YES
  - **Parallel Group**: Wave 1
  - **Blocks**: Tasks 5, 7, 8
  - **Blocked By**: None

  **References**:
  - `paper-plan.md` - prior benchmark framing.
  - `literature.md` - related work and baseline candidates.
  - `CITATION_GUIDE.md` - citation consistency for added methods.

  **Acceptance Criteria**:
  - [ ] At least one stronger generative baseline is added.
  - [ ] Baseline adaptation details are documented.
  - [ ] Benchmark discussion explains why the new comparisons matter.

  **QA Scenarios (MANDATORY — task is INCOMPLETE without these):**

  ```
  Scenario: Baseline set is stronger than before
    Tool: Bash
    Preconditions: revised benchmark section exists
    Steps:
      1. Inspect the baseline list.
      2. Verify at least one generative model is included beyond retrieval/rules.
    Expected Result: benchmark breadth increases materially.
    Evidence: .sisyphus/evidence/task-3-baseline-strength.md

  Scenario: Adaptation details are explicit
    Tool: Bash
    Preconditions: revised benchmark section exists
    Steps:
      1. Inspect the baseline adaptation notes.
      2. Confirm each new baseline has a stated mapping to the task.
    Expected Result: no baseline appears as a black box or unexplained add-on.
    Evidence: .sisyphus/evidence/task-3-baseline-adaptation.md
  ```

- [x] 4. [Evaluation] Add OOD / few-shot tests to address the tiny dataset issue — expect stronger generalization claims

  **What to do**:
  - Define held-out families or branch patterns for OOD testing.
  - Add few-shot or zero-shot generalization checks.
  - Make the small-data limitation part of the revised evaluation, not just the discussion.

  **Must NOT do**:
  - Do not treat random split performance as sufficient.
  - Do not overclaim generalization without OOD evidence.

  **Recommended Agent Profile**:
  - **Category**: `deep`
    - Reason: This affects the credibility of the whole paper.
  - **Skills**: [`research-ideation`, `paper-writing`]
    - `research-ideation`: needed to define meaningful OOD splits.
    - `paper-writing`: needed to state the generalization claim carefully.
  - **Skills Evaluated but Omitted**:
    - `idea-tournament`: not needed because the evaluation direction is already set.

  **Parallelization**:
  - **Can Run In Parallel**: YES
  - **Parallel Group**: Wave 1
  - **Blocks**: Tasks 5, 6, 7, 8
  - **Blocked By**: None

  **References**:
  - `experiments/run-matrix.md` - existing experiment structure.
  - `stage1_baseline/trajectory.md` - baseline evaluation history.
  - `stage2_tuning/trajectory.md` - tuning and split logic.

  **Acceptance Criteria**:
  - [x] At least one OOD or held-out family evaluation is reported.
  - [x] A few-shot or zero-shot setting is included.
  - [x] Claims are narrowed to what the new splits actually support.

  **QA Scenarios (MANDATORY — task is INCOMPLETE without these):**

  ```
  Scenario: OOD split is explicit and reproducible
    Tool: Bash
    Preconditions: evaluation split exists
    Steps:
      1. Inspect the split definition.
      2. Verify the OOD criterion is clearly documented.
    Expected Result: the new evaluation is reproducible and non-ambiguous.
    Evidence: .sisyphus/evidence/task-4-ood-split.md

  Scenario: Generalization claims are bounded
    Tool: Bash
    Preconditions: results table exists
    Steps:
      1. Read the results discussion.
      2. Confirm claims match the observed OOD/few-shot outcomes.
    Expected Result: no claim exceeds the evidence.
    Evidence: .sisyphus/evidence/task-4-claims-bounded.md
  ```

- [x] 5. [Validation] Add computational chemistry checks and failure analysis — expect more convincing evidence

  **What to do**:
  - Add physically meaningful in-silico checks such as conformational plausibility or energy-related screening if available in the repo workflow.
  - Use the checks to support, not replace, the method claim.
  - Document representative success and failure cases.

  **Must NOT do**:
  - Do not imply wet-lab validation.
  - Do not make the computational checks sound like definitive proof of biological function.

  **Recommended Agent Profile**:
  - **Category**: `unspecified-high`
    - Reason: Technical validation that increases trust in the revision.
  - **Skills**: [`paper-writing`, `research-ideation`]
    - `paper-writing`: needed for precise limitation language.
    - `research-ideation`: needed to choose the right level of computational evidence.
  - **Skills Evaluated but Omitted**:
    - `scientific-critical-thinking`: useful, but the task is implementation/validation-focused.

  **Parallelization**:
  - **Can Run In Parallel**: YES
  - **Parallel Group**: Wave 2
  - **Blocks**: Task 8
  - **Blocked By**: Tasks 1, 2, 4

  **References**:
  - `figures/FIGURE_CAPTIONS.md` - likely place to add validation/case-study captions.
  - `failure-case-placeholder.tex` - replace placeholder failure content.
  - `results/README.md` - document where validation artifacts should live.

  **Acceptance Criteria**:
  - [ ] At least one computational plausibility check is reported.
  - [ ] Failure analysis is documented with concrete examples.
  - [ ] No wet-lab implication is made.

  **QA Scenarios (MANDATORY — task is INCOMPLETE without these):**

  ```
  Scenario: Computational validation is present
    Tool: Bash
    Preconditions: validation outputs exist
    Steps:
      1. Inspect the validation results directory or tables.
      2. Verify at least one physical/chemical plausibility check is included.
    Expected Result: computational evidence is visible in the revision.
    Evidence: .sisyphus/evidence/task-5-computational-validation.md

  Scenario: No biological overclaiming
    Tool: Bash
    Preconditions: revised manuscript draft exists
    Steps:
      1. Search for phrases like 'biological validity', 'wet-lab confirmed', or similar.
      2. Confirm they are absent or explicitly qualified.
    Expected Result: validation claims remain computational only.
    Evidence: .sisyphus/evidence/task-5-no-overclaim.md
  ```

- [x] 6. [Qualitative evidence] Add case studies and visual comparisons — expect reviewers to see failure vs success clearly

  **What to do**:
  - Add qualitative comparisons between baseline failures and revised-method outputs.
  - Visualize branching/topology differences and representative edge cases.
  - Use figures to show why the new method is better, not just that it scores better.

  **Must NOT do**:
  - Do not add generic pretty pictures without explanatory value.
  - Do not hide failure cases.

  **Recommended Agent Profile**:
  - **Category**: `visual-engineering`
    - Reason: This task is figure- and communication-heavy.
  - **Skills**: [`paper-writing`, `scientific-visualization`]
    - `paper-writing`: needed to integrate figures into the narrative.
    - `scientific-visualization`: needed for clearer comparative figures.
  - **Skills Evaluated but Omitted**:
    - `generate-image`: not required if existing figure assets are sufficient.

  **Parallelization**:
  - **Can Run In Parallel**: YES
  - **Parallel Group**: Wave 2
  - **Blocks**: Task 8
  - **Blocked By**: Tasks 1, 4

  **References**:
  - `teaser-placeholder.tex` - replace with a meaningful visual story.
  - `method-overview-placeholder.tex` - align visuals with method explanation.
  - `failure-case-placeholder.tex` - ensure failure examples are no longer placeholders.

  **Acceptance Criteria**:
  - [x] At least one success-vs-failure qualitative comparison is added.
  - [x] Figures explain branching/topology differences.
  - [x] Placeholder figures are replaced.

  **QA Scenarios (MANDATORY — task is INCOMPLETE without these):**

  ```
  Scenario: Figures communicate the revision clearly
    Tool: Bash
    Preconditions: revised figure assets exist
    Steps:
      1. Open the figure captions and linked assets.
      2. Verify each figure has a concrete comparison purpose.
    Expected Result: visuals support the main revision story.
    Evidence: .sisyphus/evidence/task-6-figure-story.md

  Scenario: Failure cases are shown, not hidden
    Tool: Bash
    Preconditions: figure set exists
    Steps:
      1. Inspect the qualitative examples.
      2. Confirm at least one baseline failure is shown alongside success cases.
    Expected Result: the revision is honest about limitations and improvements.
    Evidence: .sisyphus/evidence/task-6-failure-cases.md
  ```

  - [x] 7. [Manuscript cleanup] Remove draft residue, tighten claims, and refresh formatting — expect a submission-ready draft

  **What to do**:
  - Remove placeholder text, TODOs, and self-talk.
  - Tighten the abstract, introduction, and limitations language.
  - Refresh formatting and ensure the revision reads like a finished submission.

  **Must NOT do**:
  - Do not leave editor comments or note-to-self prose in the paper.
  - Do not overinflate claims to compensate for missing evidence.

  **Recommended Agent Profile**:
  - **Category**: `writing`
    - Reason: This is a manuscript-polish and claims-control task.
  - **Skills**: [`paper-writing`, `paper-review`]
    - `paper-writing`: needed to rewrite and streamline the prose.
    - `paper-review`: needed to stress-test for unsupported claims.
  - **Skills Evaluated but Omitted**:
    - `paper-rebuttal`: not relevant because the goal is revision, not response writing.

  **Parallelization**:
  - **Can Run In Parallel**: YES
  - **Parallel Group**: Wave 2
  - **Blocks**: Task 8
  - **Blocked By**: Tasks 1, 2, 3, 4

  **References**:
  - `paper.tex` and `supplementary.tex` - main submission files to clean.
  - `FIGURE_CAPTIONS.md` - align captions with the revised content.
  - `CITATION_GUIDE.md` - ensure citation formatting consistency.

  **Acceptance Criteria**:
  - [ ] No placeholder or TODO text remains.
  - [ ] Claims are aligned with actual evidence.
  - [ ] Formatting is consistent across main text and supplement.

  **QA Scenarios (MANDATORY — task is INCOMPLETE without these):**

  ```
  Scenario: Draft residue removed
    Tool: Bash
    Preconditions: final manuscript draft exists
    Steps:
      1. Search for 'TODO', 'placeholder', or self-referential edit notes.
      2. Confirm none remain in the submission files.
    Expected Result: manuscript is clean and submission-ready.
    Evidence: .sisyphus/evidence/task-7-no-draft-residue.md

  Scenario: Claims match evidence
    Tool: Bash
    Preconditions: final manuscript draft exists
    Steps:
      1. Read the abstract and conclusion.
      2. Verify each major claim is supported by a result or validation section.
    Expected Result: no unsupported leap in the final wording.
    Evidence: .sisyphus/evidence/task-7-claims-match.md
  ```

---

## Final Verification Wave

- [x] F1. **Plan Compliance Audit** — `oracle`
  Verify the revision still matches the plan: hierarchy story, fallback ablation, stronger baselines, OOD evaluation, computational validation, and cleanup.
  Output: `Must Have [N/N] | Must NOT Have [N/N] | Tasks [N/N] | VERDICT: APPROVE/REJECT`

- [x] F2. **Code/Manuscript Quality Review** — `unspecified-high`
  Check build/render/test status for the manuscript workflow, plus obvious text issues, placeholder residue, and inconsistent citations.
  Output: `Build [PASS/FAIL] | Tests [N pass/N fail] | Files [N clean/N issues] | VERDICT`

- [x] F3. **Real QA** — `unspecified-high`
  Re-run the benchmark and validation workflow, inspect outputs, and confirm figures/tables reflect the revised claim.
  Output: `Scenarios [N/N pass] | Integration [N/N] | Edge Cases [N tested] | VERDICT`

- [x] F4. **Scope Fidelity Check** — `deep`
  Ensure the revision did not drift into wet-lab promises or unsupported biological claims.
  Output: `Tasks [N/N compliant] | Contamination [CLEAN/N issues] | Unaccounted [CLEAN/N files] | VERDICT`

---

## Commit Strategy

- `revision(polysaccharide): strengthen mass control and evaluation` — manuscript + figures + benchmark updates

---

## Success Criteria

### Verification Commands
```bash
command  # Expected: output
```

### Final Checklist
- [ ] Mass Utility is addressed by a real architectural change
- [ ] Stronger baselines are included
- [ ] OOD / few-shot results are reported
- [ ] Computational validation is added
- [ ] Draft residue is removed
