from __future__ import annotations

import importlib
import sys
from pathlib import Path
from typing import Callable

from .paths import DEFAULT_GLYCOWORK_DIR


def _append_local_glycowork() -> None:
    candidate = DEFAULT_GLYCOWORK_DIR.resolve()
    candidate_str = str(candidate)
    if candidate.exists() and candidate_str not in sys.path:
        sys.path.insert(0, candidate_str)


def load_canonicalizer() -> Callable[[str], str]:
    _append_local_glycowork()
    try:
        processing_module = importlib.import_module("glycowork.motif.processing")
        canonicalize = getattr(processing_module, "canonicalize_iupac")
    except Exception:
        return lambda value: value.strip()
    if callable(canonicalize):

        def canonicalize_wrapper(value: str) -> str:
            result = canonicalize(value)
            return str(result).strip()

        return canonicalize_wrapper
    return lambda value: value.strip()


def load_glycoletter_tokenizer() -> Callable[[list[str]], list[list[str]]]:
    _append_local_glycowork()
    try:
        processing_module = importlib.import_module("glycowork.motif.processing")
        tokenizer = getattr(processing_module, "min_process_glycans")
    except Exception:
        return lambda values: [
            value.replace("[", "[").replace("]", "]").split("(") for value in values
        ]
    if callable(tokenizer):

        def tokenizer_wrapper(values: list[str]) -> list[list[str]]:
            result = tokenizer(values)
            if not isinstance(result, list):
                return []
            normalized: list[list[str]] = []
            for item in result:
                if isinstance(item, list):
                    normalized.append([str(token) for token in item])
                else:
                    normalized.append([str(item)])
            return normalized

        return tokenizer_wrapper
    return lambda values: [
        value.replace("[", "[").replace("]", "]").split("(") for value in values
    ]


def local_glycowork_path() -> Path:
    return DEFAULT_GLYCOWORK_DIR.resolve()
