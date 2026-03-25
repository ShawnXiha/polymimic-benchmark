# Draft: Polysaccharide-inspired Revision

## Requirements (confirmed)
- Target: ICLR/NeurIPS-level revision
- Focus areas: Mass Utility repair and benchmark/evaluation upgrades
- Core weakness: Mass Utility = 0.0114
- Also address: weak baselines, small dataset, limited evaluation, manuscript cleanup

## Technical Decisions
- Primary revision axis: improve generation architecture to better control Mass Utility
- Secondary revision axis: strengthen benchmark protocol and evaluation depth
- RL is treated as a supporting ablation path unless it proves uniquely effective
- Main method story: hierarchical decoupling

## Scope Boundaries
- INCLUDE: algorithmic changes, stronger baselines, evaluation expansion, computational validation, manuscript cleanup
- EXCLUDE: wet-lab execution, claims of biological validity without evidence

## Test Strategy Decision
- Infrastructure exists: YES (revision uses existing scripts/docs/benchmarks)
- Automated tests: Tests-after
- Agent-Executed QA: mandatory for every task

## Open Questions
- Which architecture family should be the main method story: hierarchical decoupling, constrained decoding, or diffusion-style conditioning?
- What minimum physical/chemical validation is required for the revision narrative?
