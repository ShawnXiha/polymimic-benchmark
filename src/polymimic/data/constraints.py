from __future__ import annotations

import re
from collections import Counter


TOKEN_PATTERN = re.compile(r"[A-Za-z0-9]+")


def tokenize_canonical_glycan(glycan: str) -> list[str]:
    return TOKEN_PATTERN.findall(glycan)


def infer_composition(tokens: list[str]) -> dict[str, int]:
    monos = [token for token in tokens if not any(char.isdigit() for char in token)]
    return dict(Counter(monos))


def infer_branch_count(glycan: str) -> int:
    return glycan.count("[")


def infer_family(tokens: list[str], components: dict[str, int] | None = None) -> str:
    if components:
        return "+".join(sorted(components))
    if not tokens:
        return "unknown"
    return tokens[0].lower()
