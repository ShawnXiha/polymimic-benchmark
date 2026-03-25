# Processed Data Documentation (English)

## Included processed files

- `dataset_metadata.json` — dataset-level metadata including source directory, record counts, family list, and whether GlycoShape archives were detected
- `records.jsonl` — canonical full processed dataset
- `train.jsonl` — training split
- `validation.jsonl` — validation split
- `test.jsonl` — held-out test split

## Dataset statistics

- Total records: `883`
- Train: `584`
- Validation: `182`
- Test: `117`

## How these files were generated

The processed files were generated with:

```bash
python3 scripts/prepare_dataset.py --source-dir /home/qiang/datasets/GlycoShape
```

## Processing logic

The preparation script performs the following steps:

1. Discover GlycoShape `*.zip` archives or tabular sources
2. Extract structure fields from raw archives
3. Canonicalize glycans
4. Tokenize canonical glycans
5. Infer structural features including family, composition, branch count, and length
6. Build a canonical record table
7. Create family-aware train/validation/test splits

## Relevant implementation files

- `scripts/prepare_dataset.py`
- `src/polymimic/data/glycoshape.py`
- `src/polymimic/data/constraints.py`
- `src/polymimic/data/glycowork_loader.py`
- `src/polymimic/data/paths.py`
