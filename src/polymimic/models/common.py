from __future__ import annotations

from dataclasses import dataclass
from typing import TypeAlias

import pandas as pd


RecordLike: TypeAlias = pd.Series | dict[str, object]


@dataclass(slots=True)
class CandidateResult:
    method: str
    query_id: str
    candidate_id: str
    candidate_glycan: str
    score: float
    candidate_record: dict[str, object] | None = None


def components_to_vector(
    components: dict[str, int], vocabulary: list[str]
) -> list[float]:
    return [float(components.get(key, 0)) for key in vocabulary]


def build_component_vocabulary(records: pd.DataFrame) -> list[str]:
    vocabulary: set[str] = set()
    for components in records["components"]:
        if isinstance(components, dict):
            vocabulary.update(str(key) for key in components)
    return sorted(vocabulary)


def row_string(row: RecordLike, key: str) -> str:
    value = row.get(key, "")
    return str(value)


def row_float(row: RecordLike, key: str, default: float = 0.0) -> float:
    value = row.get(key, default)
    if value is None:
        return default
    if isinstance(value, (int, float)):
        return float(value)
    if isinstance(value, str):
        try:
            return float(value)
        except ValueError:
            return default
    return default


def row_int(row: RecordLike, key: str, default: int = 0) -> int:
    value = row.get(key, default)
    if value is None:
        return default
    if isinstance(value, int):
        return value
    if isinstance(value, float):
        return int(value)
    if isinstance(value, str):
        try:
            return int(value)
        except ValueError:
            return default
    return default


def row_components(row: RecordLike, key: str = "components") -> dict[str, int]:
    value = row.get(key, {})
    if not isinstance(value, dict):
        return {}
    normalized: dict[str, int] = {}
    for component, count in value.items():
        try:
            normalized[str(component)] = int(count)
        except (TypeError, ValueError):
            continue
    return normalized


def row_string_list(row: RecordLike, key: str) -> list[str]:
    value = row.get(key, [])
    if not isinstance(value, list):
        return []
    return [str(item) for item in value if str(item)]
