from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[3]
DEFAULT_GLYCOSHAPE_DIR = Path("/home/qiang/datasets/GlycoShape")
DEFAULT_GLYCOWORK_DIR = Path("/home/qiang/project/foodsci/polysaccharides/glycowork")


@dataclass(slots=True)
class DataPaths:
    raw_dir: Path
    processed_dir: Path
    intermediate_dir: Path

    @classmethod
    def default(cls) -> "DataPaths":
        data_dir = REPO_ROOT / "data"
        return cls(
            raw_dir=data_dir / "raw",
            processed_dir=data_dir / "processed",
            intermediate_dir=data_dir / "intermediate",
        )
