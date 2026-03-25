from __future__ import annotations

"""Simple token- and string-level structural feature inference helpers."""

import re
from collections import Counter


TOKEN_PATTERN = re.compile(r"[A-Za-z0-9]+")


def tokenize_canonical_glycan(glycan: str) -> list[str]:
    """Split a canonical glycan-like string into alphanumeric tokens."""

    return TOKEN_PATTERN.findall(glycan)


def infer_composition(tokens: list[str]) -> dict[str, int]:
    """Infer a monosaccharide-count dictionary from tokenized input."""

    monos = [token for token in tokens if not any(char.isdigit() for char in token)]
    return dict(Counter(monos))


def infer_branch_count(glycan: str) -> int:
    """Use bracket count as a lightweight topology proxy."""

    return glycan.count("[")


def infer_family(tokens: list[str], components: dict[str, int] | None = None) -> str:
    """Infer a family label from components when available, else first token."""

    if components:
        return "+".join(sorted(components))
    if not tokens:
        return "unknown"
    return tokens[0].lower()
