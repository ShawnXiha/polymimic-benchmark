# Run Matrix — Baselines, Method, and Ablations

## Global Fairness Constraints (must hold for all comparable runs)

- Same number of initial poses per method
- Same total sampling budget for sampling-family comparisons
- Report aggregate MD steps + wall-clock + GPU-hours
- Keep system preparation and evaluation scripts identical across methods
- Separate AL-policy effects from force-field effects via controlled ablations

## Stage 1 — Baseline Reproduction Matrix

| Run ID | System | Method | Init Poses | Budget | Primary Output | Status |
|---|---|---|---:|---|---|---|
| S1-R01 | Main TLR4 system | AutoDock Vina | TBD | docking-only | Top-k pose set + scores | [ ] |
| S1-R02 | Main TLR4 system | Vina-Carb | TBD | docking-only | Top-k pose set + scores | [ ] |
| S1-R03 | Main TLR4 system | Docking + Unguided MD | match S1-R02 | matched baseline | Trajectories + clustered poses | [ ] |
| S1-R04 | Main TLR4 system | AlphaFold3 + MD refine | match S1-R02 | matched baseline | Refined candidate poses | [ ] |
| S1-R05 | Secondary system | AutoDock Vina | TBD | docking-only | Top-k pose set + scores | [ ] |
| S1-R06 | Secondary system | Vina-Carb | TBD | docking-only | Top-k pose set + scores | [ ] |
| S1-R07 | Secondary system | Docking + Unguided MD | match S1-R06 | matched baseline | Trajectories + clustered poses | [ ] |
| S1-R08 | Secondary system | Weighted Ensemble baseline | match S1-R06 | matched sampling budget | Trajectories + state coverage | [ ] |

## Stage 2 — Tuning Matrix (Our Method)

| Run ID | Parameter Focus | Sweep Values | Fixed Settings | Expected Signal | Status |
|---|---|---|---|---|---|
| S2-R01 | Learning rate | coarse (3 values) | baseline policy settings | identify stable training region | [ ] |
| S2-R02 | Respawn threshold | coarse (3 values) | best LR from S2-R01 | maximize cryptic hit rate / cost | [ ] |
| S2-R03 | Novelty vs uncertainty weight | coarse (3 values) | best prior config | improve first-hitting time | [ ] |
| S2-R04 | Trajectory chunk length | coarse (3 values) | best prior config | reduce wasted trajectory length | [ ] |
| S2-R05..07 | Seed stability check | 3 seeds final config | final tuned config | variance < 5% | [ ] |

## Stage 3 — Proposed Method Comparison Matrix

| Run ID | System | Method Variant | Compared Against | Primary Metric | Status |
|---|---|---|---|---|---|
| S3-R01 | Main TLR4 | Full method (ours) | tuned baseline | cryptic hit rate / best energy | [ ] |
| S3-R02 | Main TLR4 | Full method (ours) | Vina-Carb + MD | first-hitting time / efficiency | [ ] |
| S3-R03 | Main TLR4 | Full method (ours) | WE baseline | coverage / efficiency | [ ] |
| S3-R04..06 | Main TLR4 | Full method (3 seeds) | tuned baseline | consistency across seeds | [ ] |
| S3-R07 | Secondary system | Full method | tuned baseline | transfer performance | [ ] |
| S3-R08 | Hard system | Full method | tuned baseline | hard-case advantage | [ ] |

## Stage 4 — Ablation Matrix

| Run ID | Ablation | Change | Expected Effect | Status |
|---|---|---|---|---|
| S4-R01 | w/o active reallocation | disable respawn policy | lower discovery efficiency | [ ] |
| S4-R02 | w/o learned state | manual CVs only | weaker transition detection | [ ] |
| S4-R03 | w/o polarizable refinement | remove Drude local refinement | poorer final pose ranking | [ ] |
| S4-R04 | all fixed-charge | no polarizable stage | lower physical realism in ranking | [ ] |
| S4-R05 | all Drude | Drude everywhere | similar quality, worse efficiency | [ ] |
| S4-R06 | uncertainty-only policy | remove novelty term | reduced exploration quality | [ ] |
| S4-R07 | random respawn | random restart baseline | clearly worse than ours | [ ] |

## Figure/Data Product Mapping

| Artifact | Source Runs |
|---|---|
| Fig. 1 Teaser | S3-R01 + best baseline run from S1 |
| Fig. 3 Mechanism | S3-R01 trajectory (main) |
| Fig. 4 Main comparison table | S1-R01..R08 + S3-R01..R08 |
| Fig. 5 Ablation + failure case | S4-R01..R07 + hard/failure run |

## Notes

- Replace TBD values when protocol is frozen.
- Any run violating fairness constraints must be re-run or excluded explicitly.
