from __future__ import annotations

import argparse
import json
from pathlib import Path

import pandas as pd

from polymimic.data.constraints import (
    infer_family,
)
from polymimic.data.discovery import GLYCAN_COLUMN_CANDIDATES, discover_tabular_sources
from polymimic.data.glycoshape import (
    build_glycoshape_records_dataframe,
    discover_glycoshape_archives,
)
from polymimic.data.paths import DEFAULT_GLYCOSHAPE_DIR, DataPaths


ROOT = Path(__file__).resolve().parents[1]
EXPECTED_RECORD_COLUMNS = [
    "record_id",
    "source_path",
    "raw_glycan",
    "canonical_glycan",
    "family",
    "components",
    "tokens",
    "composition",
    "branch_count",
    "length",
    "mass",
    "entropy",
    "cluster_count",
    "motifs",
]


def choose_glycan_column(frame: pd.DataFrame) -> str | None:
    """Return the first plausible glycan-bearing column name."""

    lowered = {column.lower(): column for column in frame.columns}
    for candidate in GLYCAN_COLUMN_CANDIDATES:
        if candidate in lowered:
            return lowered[candidate]
    return None


def load_table(path: Path) -> pd.DataFrame:
    """Load a tabular source using a suffix-based parser choice."""

    suffix = path.suffix.lower()
    if suffix == ".csv":
        return pd.read_csv(path)
    if suffix == ".tsv":
        return pd.read_csv(path, sep="\t")
    if suffix == ".json":
        return pd.read_json(path)
    if suffix == ".jsonl":
        return pd.read_json(path, lines=True)
    return pd.read_csv(path, sep=None, engine="python")


def build_records_dataframe_from_tables(source_dir: Path) -> pd.DataFrame:
    """Build the processed-record schema from generic tabular glycan sources."""

    from polymimic.data.constraints import (
        infer_branch_count,
        infer_composition,
        tokenize_canonical_glycan,
    )
    from polymimic.data.glycowork_loader import load_canonicalizer

    canonicalize = load_canonicalizer()
    frames: list[pd.DataFrame] = []
    for source_path in discover_tabular_sources(source_dir):
        table = load_table(source_path)
        glycan_column = choose_glycan_column(table)
        if glycan_column is None:
            continue
        subset = table[[glycan_column]].copy()
        subset = subset.rename(columns={glycan_column: "raw_glycan"})
        subset["source_path"] = str(source_path)
        frames.append(subset)
    if not frames:
        return pd.DataFrame(columns=EXPECTED_RECORD_COLUMNS)
    combined = pd.concat(frames, ignore_index=True)
    combined = combined.dropna(subset=["raw_glycan"]).copy()
    combined["raw_glycan"] = combined["raw_glycan"].astype(str)
    combined["canonical_glycan"] = combined["raw_glycan"].map(canonicalize)
    combined["tokens"] = combined["canonical_glycan"].map(tokenize_canonical_glycan)
    combined["composition"] = combined["tokens"].map(infer_composition)
    combined["branch_count"] = combined["canonical_glycan"].map(infer_branch_count)
    combined["length"] = combined["tokens"].map(len)
    combined["family"] = combined["tokens"].map(
        lambda tokens: infer_family(tokens, None)
    )
    combined["record_id"] = [f"glycan_{idx:06d}" for idx in range(len(combined))]
    # Tabular fallback sources often lack the richer metadata carried by
    # GlycoShape archives, so we materialize explicit defaults to keep the
    # downstream record schema stable.
    combined["components"] = combined["composition"].map(dict)
    combined["mass"] = 0.0
    combined["entropy"] = 0.0
    combined["cluster_count"] = 0
    combined["motifs"] = [[] for _ in range(len(combined))]
    return combined[EXPECTED_RECORD_COLUMNS]


def build_records_dataframe(source_dir: Path) -> pd.DataFrame:
    """Prefer GlycoShape archives and fall back to generic tabular sources."""

    archives = discover_glycoshape_archives(source_dir)
    if archives:
        records = build_glycoshape_records_dataframe(source_dir)
        if not records.empty:
            return records
    return build_records_dataframe_from_tables(source_dir)


def split_by_family(
    records: pd.DataFrame,
) -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    """Create coarse family-based train/validation/test splits."""

    families = sorted(records["family"].fillna("unknown").unique())
    test_families = set(families[::5])
    validation_families = set(families[1::5]) - test_families
    test = records[records["family"].isin(test_families)].copy()
    validation = records[records["family"].isin(validation_families)].copy()
    train = records[~records["family"].isin(test_families | validation_families)].copy()
    if train.empty and not records.empty:
        train = records.sample(frac=0.7, random_state=7)
        remaining = records.drop(train.index)
        validation = (
            remaining.sample(frac=0.5, random_state=7)
            if not remaining.empty
            else remaining
        )
        test = remaining.drop(validation.index)
    return train, validation, test


def main() -> None:
    """Build processed dataset files and dataset-level metadata."""

    parser = argparse.ArgumentParser(
        description="Prepare polysaccharide-inspired dataset from raw sources"
    )
    parser.add_argument(
        "--source-dir",
        type=Path,
        default=DEFAULT_GLYCOSHAPE_DIR,
        help="Raw source directory",
    )
    args = parser.parse_args()

    paths = DataPaths.default()
    for directory in (paths.raw_dir, paths.processed_dir, paths.intermediate_dir):
        directory.mkdir(parents=True, exist_ok=True)

    records = build_records_dataframe(args.source_dir)
    train, validation, test = split_by_family(records)

    records_path = paths.processed_dir / "records.jsonl"
    train_path = paths.processed_dir / "train.jsonl"
    validation_path = paths.processed_dir / "validation.jsonl"
    test_path = paths.processed_dir / "test.jsonl"
    metadata_path = paths.processed_dir / "dataset_metadata.json"

    records.to_json(records_path, orient="records", lines=True)
    train.to_json(train_path, orient="records", lines=True)
    validation.to_json(validation_path, orient="records", lines=True)
    test.to_json(test_path, orient="records", lines=True)

    metadata = {
        "source_dir": str(args.source_dir),
        "num_records": int(len(records)),
        "num_train": int(len(train)),
        "num_validation": int(len(validation)),
        "num_test": int(len(test)),
        "families": sorted(records["family"].dropna().unique().tolist()),
        "has_glycoshape_archives": bool(discover_glycoshape_archives(args.source_dir)),
    }
    metadata_path.write_text(json.dumps(metadata, indent=2), encoding="utf-8")


if __name__ == "__main__":
    main()
