# Data Processing and Analysis Methods (English)

## Scope

This folder documents the methods used to transform raw GlycoShape archives into a curated dataset and to analyze generated polysaccharide-inspired candidates.

## Data processing methods

### Raw input parsing

- `src/polymimic/data/glycoshape.py`
  - discovers raw `*.zip` archives
  - reads `data.json` inside each archive
  - extracts raw structure representations and metadata

### Canonicalization and feature extraction

- `src/polymimic/data/glycowork_loader.py`
  - loads the canonicalizer used for glycan normalization
- `src/polymimic/data/constraints.py`
  - tokenizes canonical glycans
  - infers composition
  - infers branch count
  - infers family labels

### Dataset assembly and splitting

- `scripts/prepare_dataset.py`
  - builds canonical records
  - writes `records.jsonl`
  - creates family-aware `train/validation/test` splits
  - writes `dataset_metadata.json`

## Analysis methods

### Baseline evaluation

- `scripts/run_benchmark.py`
- `src/polymimic/models/baselines.py`
- `src/polymimic/eval/benchmark.py`

These files implement baseline methods including rule-based and retrieval-based approaches and produce initial benchmark outputs.

### Hyperparameter tuning

- `scripts/run_stage2_tuning.py`

This stage tunes reranking weights and reports the best configuration across multiple random seeds.

### Proposed method evaluation

- `scripts/run_stage3_method.py`
- `src/polymimic/models/constraint_method.py`

These files evaluate the family-aware generation methods and compare them against the tuned baseline.

### Ablation analysis

- `scripts/run_stage4_ablation.py`

This stage removes or modifies specific components to quantify their contribution.

### Metrics

- `src/polymimic/eval/metrics.py`

The analysis computes metrics including:

- validity
- constraint satisfaction
- novelty
- target-family control
- mass utility
- diversity
- self-retrieval rate
- branch accuracy (for branch-sensitive ablation analysis)

## High-level planning references

- `planning/experiments/experiment-plan.md`
- `experiments/pipeline-tracker.md`
