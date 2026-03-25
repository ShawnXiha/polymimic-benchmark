from __future__ import annotations

import json
import zipfile
from pathlib import Path
from typing import Any

import pandas as pd

from .constraints import (
    infer_branch_count,
    infer_composition,
    infer_family,
    tokenize_canonical_glycan,
)
from .glycowork_loader import load_canonicalizer


def discover_glycoshape_archives(base_dir: Path) -> list[Path]:
    if not base_dir.exists():
        return []
    return sorted(path for path in base_dir.glob("*.zip") if path.is_file())


def _read_data_json(archive_path: Path) -> dict[str, Any] | None:
    try:
        with zipfile.ZipFile(archive_path) as zf:
            return json.loads(zf.read("data.json"))
    except Exception:
        return None


def _select_raw_glycan(archetype: dict[str, Any]) -> str:
    for key in ("iupac_extended", "wurcs", "glycoct", "smiles", "name"):
        value = archetype.get(key)
        if isinstance(value, str) and value.strip():
            return value.strip()
    return ""


def _normalize_components(value: object) -> dict[str, int]:
    if not isinstance(value, dict):
        return {}
    normalized: dict[str, int] = {}
    for key, item in value.items():
        try:
            normalized[str(key)] = int(item)
        except Exception:
            continue
    return normalized


def _normalize_motifs(archetype: dict[str, Any]) -> list[str]:
    motifs = archetype.get("motifs")
    if isinstance(motifs, list):
        return [str(item) for item in motifs if str(item)]
    return []


def _cluster_count(archetype: dict[str, Any]) -> int:
    clusters = archetype.get("clusters")
    if isinstance(clusters, dict):
        return len(clusters)
    return 0


def build_glycoshape_records_dataframe(source_dir: Path) -> pd.DataFrame:
    canonicalize = load_canonicalizer()
    records: list[dict[str, object]] = []
    for archive_path in discover_glycoshape_archives(source_dir):
        payload = _read_data_json(archive_path)
        if not payload:
            continue
        archetype = payload.get("archetype", payload)
        if not isinstance(archetype, dict):
            continue
        typed_archetype = dict(archetype)
        raw_glycan = _select_raw_glycan(typed_archetype)
        if not raw_glycan:
            continue
        canonical = canonicalize(raw_glycan)
        tokens = tokenize_canonical_glycan(canonical)
        components = _normalize_components(typed_archetype.get("components"))
        composition = _normalize_components(typed_archetype.get("composition"))
        family = infer_family(tokens, components)
        record_id = str(typed_archetype.get("ID", archive_path.stem))
        records.append(
            {
                "record_id": record_id,
                "source_path": str(archive_path),
                "raw_glycan": raw_glycan,
                "canonical_glycan": canonical,
                "family": family,
                "components": components,
                "tokens": tokens,
                "composition": composition
                if composition
                else infer_composition(tokens),
                "branch_count": infer_branch_count(canonical),
                "length": int(
                    round(float(typed_archetype.get("length", len(tokens))) * 10)
                ),
                "mass": float(typed_archetype.get("mass", 0.0) or 0.0),
                "entropy": float(typed_archetype.get("entropy", 0.0) or 0.0),
                "cluster_count": _cluster_count(typed_archetype),
                "motifs": _normalize_motifs(typed_archetype),
                "glytoucan": str(typed_archetype.get("glytoucan", "")),
                "wurcs": str(typed_archetype.get("wurcs", "")),
                "glycoct": str(typed_archetype.get("glycoct", "")),
                "smiles": str(typed_archetype.get("smiles", "")),
            }
        )
    return pd.DataFrame.from_records(records)
