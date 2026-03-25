from __future__ import annotations

from pathlib import Path


SUPPORTED_SUFFIXES = {".csv", ".tsv", ".txt", ".json", ".jsonl"}
GLYCAN_COLUMN_CANDIDATES = (
    "glycan",
    "glycan_iupac",
    "iupac",
    "structure",
    "sequence",
    "wurcs",
    "glycoct",
)


def discover_tabular_sources(base_dir: Path) -> list[Path]:
    if not base_dir.exists():
        return []
    return sorted(
        path
        for path in base_dir.rglob("*")
        if path.is_file() and path.suffix.lower() in SUPPORTED_SUFFIXES
    )
