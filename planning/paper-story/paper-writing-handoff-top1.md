# Paper Writing Handoff — Top-1 Idea

## Story Summary

- **Task**: discover biologically relevant binding poses for highly flexible glycans interacting with immune receptors, especially cryptic poses missed by static methods.
- **Challenge**: static docking and static structure prediction miss induced fit and rare pocket opening; brute-force MD is too inefficient.
- **Insight**: most trajectory budget is wasted oversampling explored basins; active reallocation toward frontier states can accelerate barrier crossing.
- **Contribution**: a closed-loop active-learning-guided sampling framework with polarizable refinement and a fair benchmark for cryptic-pose discovery.
- **Advantage**: better search efficiency, better cryptic-pose discovery, and stronger biological plausibility under matched budgets.

## Method Subsections

1. Initial pose generation
2. State representation / low-dimensional progress coordinates
3. Active trajectory reallocation policy
4. Candidate cryptic-pose discovery and ranking
5. Polarizable local refinement
6. Free-energy and structural validation

## Key Claims

1. More efficient discovery than docking+MD and unguided MD
2. Discovery of structurally distinct cryptic poses absent from baseline outputs
3. Search gain comes primarily from adaptive reallocation, not only force-field choice
4. Data-driven state representation is more robust than hand-designed CVs
5. Benefit is strongest on hard/flexible systems

## Required Experiments

- Baselines: AutoDock Vina, Vina-Carb, BALLDock/SLICK, docking+MD, AlphaFold 3 + MD, weighted-ensemble/adaptive-sampling family, optional GNINA
- Systems: main TLR4 system, second TLR4-related system, selectin–glycan, lectin–glycan, hard cryptic/flexible subset
- Core ablations: no AL, manual CVs, no Drude refinement, all-fixed-charge, all-Drude
- Stress tests: hard flexible case + honest failure case

## Required Figures

- Fig. 1 teaser: baseline pose vs cryptic pose under matched budget
- Fig. 2 pipeline figure: highlight state encoding + active reallocation policy
- Fig. 3 mechanism figure: pocket opening and basin transition
- Fig. 4 main quantitative comparison
- Fig. 5 ablation + failure case

## Fallback Narrative

If absolute energy improvement is modest, pivot to efficiency/robustness: similar-quality poses under lower budget, or better performance on hard flexible systems.
