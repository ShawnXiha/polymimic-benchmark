from __future__ import annotations

"""Tests for dataset construction from GlycoShape-style archives."""

import json
import zipfile
from pathlib import Path

from polymimic.data.glycoshape import build_glycoshape_records_dataframe


def test_build_glycoshape_records_dataframe(tmp_path: Path) -> None:
    """The archive loader should preserve key metadata and derived features."""

    archive_path = tmp_path / "GS99999.zip"
    payload = {
        "archetype": {
            "ID": "GS99999",
            "iupac_extended": "β-D-Galp-(1→4)-D-Glc",
            "components": {"Gal": 1, "Glc": 1},
            "composition": {"Hex": 2},
            "length": 2.0,
            "mass": 342.0,
            "entropy": 1.5,
            "clusters": {"Cluster 0": 100.0},
            "motifs": ["simple"],
            "wurcs": "demo",
            "glycoct": "demo",
            "smiles": "demo",
            "glytoucan": "GTEST",
        }
    }
    with zipfile.ZipFile(archive_path, "w") as zf:
        zf.writestr("data.json", json.dumps(payload))
    frame = build_glycoshape_records_dataframe(tmp_path)
    assert len(frame) == 1
    row = frame.iloc[0]
    assert row["record_id"] == "GS99999"
    assert row["family"] == "Gal+Glc"
    assert row["cluster_count"] == 1
