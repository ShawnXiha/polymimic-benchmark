# Experiment Execution Checklist — Top-1 Paper Plan

## 0. Success Gates

- [ ] Same initial pose count across all compared methods
- [ ] Same total sampling budget across sampling-family baselines
- [ ] At least 2 biologically distinct test systems completed
- [ ] At least 1 hard/flexible stress-test system completed
- [ ] At least 1 controlled failure case documented
- [ ] Every paper claim mapped to one planned table/figure

---

## 1. Benchmark Protocol Freeze

### 1.1 Core protocol
- [ ] Freeze the **minimal defensible claim**
- [ ] Freeze the **fair budget definition** (aggregate MD time, steps, wall-clock, GPU-hours)
- [ ] Freeze the **pose initialization count** for all methods
- [ ] Freeze the **main evaluation metrics**
- [ ] Freeze the **main system list** and backup systems

### 1.2 Output files to maintain
- [ ] Create one experiment tracking sheet for all runs
- [ ] Create one claim-to-evidence tracking sheet
- [ ] Create one figure asset tracker

---

## 2. System Selection & Data Preparation

### 2.1 Main systems
- [ ] Select main **TLR4/MD-2 + immunomodulatory polysaccharide** system
- [ ] Select second **TLR4/MD-2 + structurally distinct glycan/mimetic** system
- [ ] Select one **selectin–glycan** reference system
- [ ] Select one **lectin–glycan** reference system
- [ ] Select one **hard cryptic/flexible** induced-fit system

### 2.2 Structure preparation
- [ ] Prepare receptor structures consistently across all systems
- [ ] Prepare glycan/polysaccharide structures consistently across all systems
- [ ] Define protonation / ionization assumptions
- [ ] Define solvent / ion setup rules
- [ ] Record all preprocessing assumptions in one methods note

### 2.3 Reference data
- [ ] Confirm which systems have reference poses for RMSD evaluation
- [ ] Confirm which systems support free-energy comparison only
- [ ] Mark systems suitable for qualitative-only stress tests

---

## 3. Baseline Execution

### 3.1 Static docking baselines
- [ ] Run **AutoDock Vina** on all core systems
- [ ] Run **Vina-Carb** on all core systems
- [ ] Run **BALLDock/SLICK** on all core systems if operationally feasible
- [ ] Save top-k poses for each baseline
- [ ] Normalize pose ranking outputs into one comparable format

### 3.2 Static+dynamic practical baseline
- [ ] Run **Docking + unguided MD** starting from matched top poses
- [ ] Use the same fixed-charge force field as exploration stage in our method
- [ ] Record trajectory budget and convergence status

### 3.3 Structure-prediction baseline
- [ ] Generate **AlphaFold 3 glycan complex prediction** or equivalent static structure baseline
- [ ] Refine with matched MD protocol
- [ ] Save resulting candidate poses and quality metrics

### 3.4 Adaptive/enhanced sampling baseline
- [ ] Run one **Weighted Ensemble / adaptive sampling** baseline under matched budget
- [ ] Match initialization count and total sampling budget to our method as closely as possible
- [ ] Record unique-state discovery and first-hitting time

### 3.5 Optional AI docking baseline
- [ ] Evaluate whether **GNINA** is representation-compatible with glycan systems
- [ ] If feasible, run GNINA on the main and second systems
- [ ] If not feasible, explicitly document why it is excluded

---

## 4. Our Method Execution

### 4.1 Initialization stage
- [ ] Generate 10–20 initial candidate poses per system
- [ ] Confirm same initialization count used in matched baselines
- [ ] Save all starting poses for later novelty comparison

### 4.2 State representation / CV stage
- [ ] Define **manual torsion-only CVs** baseline
- [ ] Define **pocket-only descriptor** baseline
- [ ] Train or derive **learned / tICA state representation**
- [ ] Verify state coordinates separate known basins on one pilot system

### 4.3 Active reallocation stage
- [ ] Implement/execute **novelty-aware frontier respawn** policy
- [ ] Execute **uncertainty-only** reallocation variant
- [ ] Execute **random respawn** variant
- [ ] Log respawn decisions, basin occupancy, and stopped trajectories

### 4.4 Candidate discovery stage
- [ ] Cluster discovered poses for each system
- [ ] Rank pose clusters by energy/stability/novelty
- [ ] Tag candidate clusters as canonical vs potentially cryptic

### 4.5 Refinement stage
- [ ] Run **fixed-charge exploration + Drude refinement** (ours)
- [ ] Run **all fixed-charge** variant
- [ ] Run **all Drude** variant if compute permits
- [ ] Save refined structures and free-energy comparisons

---

## 5. Core Ablations

### 5.1 Big-table ablations
- [ ] Full model (ours)
- [ ] w/o active reallocation
- [ ] w/o learned state representation
- [ ] w/o polarizable refinement
- [ ] fixed-charge exploration + fixed-charge refinement only

### 5.2 Small-table design choices
- [ ] Acquisition policy comparison complete
- [ ] State representation comparison complete
- [ ] Exploration/refinement split comparison complete

---

## 6. Metrics & Analysis

### 6.1 Primary metrics
- [ ] Top-1 / Top-k pose RMSD computed where reference exists
- [ ] Lowest binding free energy among stable poses computed
- [ ] Unique pose clusters counted
- [ ] Cryptic-pose hit rate computed
- [ ] First-hitting time to target basin computed
- [ ] Aggregate MD time / wall-clock / GPU-hours tabulated
- [ ] Pose physical validity checks completed
- [ ] Coverage of state / CV space computed

### 6.2 Fairness checks
- [ ] Same initial pose count verified across methods
- [ ] Same total budget verified across adaptive methods
- [ ] Same reporting units used for efficiency comparisons
- [ ] Force-field contribution separated from AL-policy contribution

### 6.3 Claim support checks
- [ ] C1 supported or revised
- [ ] C2 supported or revised
- [ ] C3 supported or revised
- [ ] C4 supported or revised
- [ ] C5 supported or revised

---

## 7. Stress Tests & Scope Boundary

### 7.1 Stress tests
- [ ] Run one hard flexible case where docking stays at surface poses
- [ ] Run one cross-system generalization case
- [ ] Compare performance on easy canonical vs hard flexible cases

### 7.2 Honest weakness / failure case
- [ ] Select one case where exploration remains diffuse across shallow basins
- [ ] Save representative trajectory visualizations
- [ ] Write one-sentence explanation of why the method struggles there

---

## 8. Figure Production Checklist

### Fig. 1 — Teaser
- [ ] Select one representative main-system result
- [ ] Prepare baseline pose vs cryptic pose side-by-side
- [ ] Add matched-budget annotation

### Fig. 2 — Pipeline
- [ ] Draw input → state encoding → adaptive sampler → candidate discovery → refinement → output
- [ ] Highlight active reallocation and state representation as novel modules

### Fig. 3 — Mechanism
- [ ] Plot pocket geometry over time
- [ ] Plot glycan insertion depth / contact evolution
- [ ] Plot state-space transition into new basin

### Fig. 4 — Quantitative comparison
- [ ] Main comparison table complete
- [ ] Efficiency plot complete

### Fig. 5 — Ablation + failure
- [ ] Core ablation visualization complete
- [ ] Controlled failure case visualization complete

---

## 9. Writing-Readiness Gates

- [ ] Main comparison table ready
- [ ] Core ablation table ready
- [ ] Teaser figure ready
- [ ] Pipeline figure ready
- [ ] One mechanism figure ready
- [ ] One failure case ready
- [ ] All unsupported claims removed or narrowed
- [ ] Fallback narrative chosen if top-line result is modest

---

## 10. Priority Order (Do First)

1. [ ] Freeze systems, budgets, and initialization fairness
2. [ ] Run Vina / Vina-Carb / docking+MD on main system
3. [ ] Run our full method on main system
4. [ ] Produce first teaser-quality example
5. [ ] Run WE/adaptive baseline on main system
6. [ ] Run core ablations on main system
7. [ ] Expand to second and third systems
8. [ ] Add hard case + failure case
9. [ ] Finalize tables/figures for writing
