from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path


@dataclass(slots=True)
class DatasetRecord:
    record_id: str
    source_path: str
    raw_glycan: str
    canonical_glycan: str
    family: str
    components: dict[str, int] = field(default_factory=dict)
    tokens: list[str] = field(default_factory=list)
    composition: dict[str, int] = field(default_factory=dict)
    branch_count: int = 0
    length: int = 0
    mass: float = 0.0
    entropy: float = 0.0
    cluster_count: int = 0
    motifs: list[str] = field(default_factory=list)


@dataclass(slots=True)
class PreparedDataset:
    records_path: Path
    train_path: Path
    validation_path: Path
    test_path: Path
    metadata_path: Path
