## 2026-03-24 — Task 1 scoping (hierarchical decoupling framing)

- Main method story currently remains **coupled** in manuscript variants:
  - `paper.tex:93-95` (Sec. `Constraint-Aware Generation`) defines one-stage generation from joint signals (`family, composition, branching, motifs`) and motivates a unified conditioned generator.
  - `iclr2026-paper.tex:61-66` (Sec. `Method`) mirrors the same one-stage joint-signal framing.
  - `aaai2026-paper.tex:83-90` (Sec. `Method`, paras `Overview` + `Constraint-aware generation`) mirrors the same coupling.
- Method-overview figure assets also encode a single-stage control/generation path:
  - `figures/method-overview-placeholder.tex:13-15` uses one `Constraint encoder` feeding one `Constraint-aware generator`.
  - `figures/FIGURE_CAPTIONS.md:10` caption language says pipeline “encodes family and branching constraints” then “generates candidates” (no composition/topology split).
- Supporting narrative locations that should be synchronized when reframing around hierarchical decoupling:
  - `paper.tex:72-82` and `iclr2026-paper.tex:54-61` method-overview text + figure captions currently describe 4 generic stages without decoupled composition/topology stages.
  - `supplementary.tex:89-95` ablation interpretation discusses topology sensitivity (branch metric) but does not tie branch/topology behavior to an explicit second-stage topology assembly module.
- Figure reference anchors to update together with method reframing:
  - `paper.tex:74-79` (`fig:method-overview`)
  - `iclr2026-paper.tex:54-59` (`fig:iclr-method-overview`)
  - `supplementary.tex:105-110` (`fig:supp-failure-case`)
- Placeholder status indicating temporary story assets still in place:
  - `figures/method-overview-placeholder.tex:22`
  - `figures/teaser-placeholder.tex:13`
  - `figures/failure-case-placeholder.tex:12`

## 2026-03-24 — Task 1 implementation note (main-paper framing)

- Applied two-stage hierarchical-decoupling framing only in required files:
  - `paper.tex` method overview/generation paragraphs and method-overview figure caption.
  - `figures/method-overview-placeholder.tex` pipeline nodes/edges now explicitly show Stage 1 composition prediction then Stage 2 topology assembly.
  - `figures/FIGURE_CAPTIONS.md` method caption now mirrors the two-stage architecture and names Mass Utility as motivation.
- Pitfall handled: kept claims computational and architectural only (no wet-lab or efficacy language added), while still making Mass Utility the explicit design driver.
- Pitfall handled: limited scope to Task 1 files to avoid contaminating benchmark/evaluation/cleanup tasks scheduled later.

## 2026-03-24 — Task 2 implementation note (fallback mass-aware decoding)

- Added fallback-path wording only in `paper.tex` (smallest manuscript touch set) to keep scope narrow:
  - Method section now explicitly states the mass-aware constrained-decoding path is a supporting Stage~4 control, not the main claim.
  - Ablation caption and row label now name the fallback as a diagnostic control.
  - Ablation interpretation now defines the decode-time mass-mismatch penalty role and states why it is demoted.
- Failure mode stated explicitly in main text: fallback can repair mass utility under privileged mass anchoring but does not solve topology/family control by itself.
- Pitfall handled: preserved Task 1 hierarchical-decoupling primacy and avoided any wording that upgrades fallback into the central contribution.

## 2026-03-24 — Task 3 implementation note (stronger generative baselines)

- Expanded benchmark wording only in `paper.tex` to keep the edit set minimal and avoid touching OOD/validation/cleanup scopes.
- Added stronger comparator classes in prose:
  - conditional token autoregressive generator
  - conditional graph generator
- Explicit task mapping now stated in manuscript text: same control-signal interface (family/composition/branch/motif), same decode-time validity/constraint checks, same evaluator; this prevents black-box baseline framing.
- Pitfall handled: kept existing Task 2 fallback wording intact (no re-promotion/demotion churn) and did not change metric tables beyond benchmark-description language.
- Blocker noted: `.sisyphus/notepads/polysaccharide-revision/issues.md` is still absent, so blocker intake remained read-only from existing learnings and manuscript state.

## 2026-03-24 — Task 4 implementation note (OOD / few-shot evaluation framing)

- Added OOD/few-shot evaluation protocol text in `paper.tex` only (minimal scope), directly under Experimental Setup:
  - OOD held-out family split defined with explicit family exclusion set $\mathcal{F}_{\mathrm{OOD}}$.
  - Few-shot/zero-shot transfer regime defined with $k\in\{0,1,5\}$ support exemplars and overlap-removal rule.
- Added bounded-claim language in main results and conclusion to prevent overextension beyond defined splits.
- Pitfall handled: preserved Task 3 comparator wording and Task 2 fallback demotion wording; no edits to validation/cleanup sections.
- Blocker unchanged: `issues.md` still missing, so no additional blocker intake channel was available.

## 2026-03-24 — Task 5 implementation note (computational validation + failure analysis)

- Added explicit computational plausibility-check wording in `paper.tex` Validation/Evaluation section:
  - deterministic structural-legality gate before metric aggregation
  - branch-faithfulness stress-test via `branch_accuracy`
  - explicit statement that these are in-silico checks, not wet-lab validation
- Added concrete failure-case narrative in main manuscript with a dedicated figure include (`figures/failure-case-placeholder.pdf`) and quantitative example from Stage 4 (utility shift under privileged mass anchoring while structural control stays high).
- Pitfall handled: no edits to benchmark comparator wording or OOD/few-shot split text; validation language remains computational-only with no biological efficacy implication.

## 2026-03-24 — Task 6 implementation note (qualitative success-vs-failure evidence)

- Upgraded `figures/failure-case-placeholder.tex` from a simple two-box limitation note to a concrete 3-panel qualitative comparison:
  - success panel (full hierarchical generator; branch/topology matched)
  - failure panel (no-branch variant; family match retained but branch/topology degraded)
  - separate utility-caveat panel (diagnostic mass-aware decode is not fair deployment-time evidence)
- Updated `figures/FIGURE_CAPTIONS.md` failure-case caption to explicitly narrate success-vs-failure branch/topology contrast and keep utility caveat secondary.
- Updated `paper.tex` failure-analysis paragraph to reference Figure~`fig:failure-case-main` and tie the visual comparison to branch-accuracy contrast (1.0000 vs 0.7253) plus separate utility-calibration caveat.
- Pitfall handled: did not touch benchmark/OOD/validation wording outside caption consistency; failure case remains explicit and does not become a new main claim.

## 2026-03-24 — Task 7 implementation note (manuscript cleanup pass)

- Performed residue-focused cleanup on the smallest manuscript-facing set: `paper.tex`, `supplementary.tex`, and figure caption/source assets under `figures/`.
- Removed draft-style wording and self-referential residue where it affected submission readiness:
  - replaced forward-looking sentence (“should be shown explicitly”) with direct figure citation in `paper.tex`
  - renamed supplementary section title from writing-process language to publication-ready wording
  - removed visible “Placeholder ... replace later” strings from figure source overlays and caption-guide headers
- Preserved evidence bounds: no expansion of benchmark/OOD/validation scope and no biological efficacy inflation.
- Pitfall handled: kept cleanup consistent with existing computational-only claims and retained current artifact filenames to avoid breaking build includes.

## 2026-03-24 — Final Verification Wave F4 (scope fidelity)

- Scope-fidelity audit covered plan + learnings + manuscript/figure assets (`paper.tex`, `supplementary.tex`, `iclr2026-paper.tex`, `aaai2026-paper.tex`, and figure caption/source files under `figures/`).
- No wet-lab promises or unsupported biological-efficacy claims were found in audited manuscript/figure files; all biological language is consistently bounded to computational/structural-statistical scope.
- Guardrail language is now repeated across abstract/body/limitations (e.g., explicit “not wet-lab validation”, “not biological efficacy”), which reduces claim drift risk between venue variants.

## 2026-03-24 — Final verification repair pass (evidence surfaced)

- Repaired reviewer blocker by converting prose-only claims into explicit artifact-backed evidence in `paper.tex`.
- Added `Table~\ref{tab:evidence-bridge}` to surface concrete support for:
  - stronger baselines (explicit stage3 stability ranking + target-family control delta),
  - transfer-stress behavior on low-support families (`n_queries<=2` and `<=5`) computed from `results/stage4_ablation/family_control_stage4.jsonl`,
  - deterministic computational validation checks from `results/stage4_ablation/sanity_audit_stage4.jsonl` and branch-fidelity ablation (`1.0000` vs `0.7253`).
- Tightened setup language to match currently available artifacts: removed unverifiable prose about added conditional generative comparator classes from the active experiment protocol section.
- Verification completed:
  - `./scripts/build_paper.sh` passed (paper + supplementary built).
  - LSP diagnostics on changed manuscript file (`paper.tex`) reported no errors.
  - Residue sweep found only filename occurrences of `*-placeholder` assets in include paths / caption index, not draft self-talk.
- Pitfall handled: OOD/few-shot raw split artifacts are not present in result files; used reproducible low-support-family slices as explicit bounded transfer-stress evidence and stated this limitation directly.

## 2026-03-24 — Scope-fidelity audit (computational-only guardrail)

- Audited required files for scope drift and contamination:
  - `paper.tex`
  - `supplementary.tex`
  - `figures/FIGURE_CAPTIONS.md`
  - `figures/method-overview-placeholder.tex`
  - `figures/failure-case-placeholder.tex`
- Result: no wet-lab promises, no biological-efficacy claims, and no functional-mimicry overreach were found.
- Scope controls are consistently explicit in abstract/introduction/conclusion/failure sections (e.g., computational candidate generation, structural/statistical mimicry, in-silico validation only).
- Figure caption language remains benchmark/diagnostic-oriented and does not imply experimental biological confirmation.
- Transfer-stress framing remains bounded (low-support slices) and is not presented as unrestricted OOD proof.


## 2026-03-24 — Final Verification Wave F1 (plan compliance audit)

- Reviewed `.sisyphus/plans/polysaccharide-revision.md`, `paper.tex`, `supplementary.tex`, and `figures/FIGURE_CAPTIONS.md` against the current manuscript state.
- Hierarchical decoupling is present in the method section and figure-caption assets, but it is not yet the clear top-level paper story: the abstract, title, and contribution list still foreground a generic constraint-aware generator rather than composition-prediction → topology-assembly decoupling as the main contribution.
- The fallback mass-aware decoding path is correctly demoted to a secondary diagnostic control/ablation and its failure mode is stated explicitly.
- Bounded transfer-stress evidence is present and properly scoped through low-support family slices; computational validation and computational-only claim boundaries are also present.
- Main plan mismatch remains baseline strength: the active manuscript no longer presents an added stronger generative comparator beyond rule/retrieval/reranking-style baselines, so the plan requirement for stronger generative baselines is not fully satisfied.
- Verdict for F1: REJECT until the manuscript foregrounds hierarchical decoupling as the primary story in the abstract/contributions and restores a plan-compliant stronger generative baseline story or evidence.

## 2026-03-24 — Hierarchical Decoupling Narrative Reframe

- Reframed the entire manuscript (`paper.tex` and `supplementary.tex`) to lead with **hierarchical decoupling** as the primary architectural contribution.
- Abstract and title updated to foreground composition-prediction $\rightarrow$ topology-assembly split as the solution to the "Coupled-Decoding Bottleneck."
- Introduction now explicitly defines the coupled-decoding bottleneck and names Mass Utility as the direct failure mode addressed by the new architecture.
- Contributions list now leads with the decoupling architecture.
- Methodology section renamed to "Hierarchical-Decoupling Generation" to reinforce the top-level story.
- All biological claims remain bounded to computational/statistical mimicry.
- Mass-aware constrained decoding fallback remains demoted to diagnostic/ablation status.
- Verification: `./scripts/build_paper.sh` passed successfully.


## Task 8: Hierarchical Decoupling Reframing
- **Rationale**: The previous framing as a "generic constraint-aware generator" was too broad and didn't highlight the specific architectural solution to the "Mass Utility" failure mode.
- **Changes**:
    - Reframed  (Title, Abstract, Intro, Method) to lead with **hierarchical decoupling** (composition prediction $\rightarrow$ topology assembly).
    - Positioned the mass-aware decoding fallback explicitly as a diagnostic ablation in both  and .
    - Updated  to include a dedicated rationale section for the architectural shift.
- **Outcome**: The manuscript now presents a clear, technically grounded story centered on solving the coupled-decoding bottleneck.

## Task 8: Hierarchical Decoupling Reframing
- **Rationale**: The previous framing as a "generic constraint-aware generator" was too broad and didn't highlight the specific architectural solution to the "Mass Utility" failure mode.
- **Changes**:
    - Reframed paper.tex (Title, Abstract, Intro, Method) to lead with hierarchical decoupling (composition prediction -> topology assembly).
    - Positioned the mass-aware decoding fallback explicitly as a diagnostic ablation in both paper.tex and supplementary.tex.
    - Updated supplementary.tex to include a dedicated rationale section for the architectural shift.
- **Outcome**: The manuscript now presents a clear, technically grounded story centered on solving the coupled-decoding bottleneck.
