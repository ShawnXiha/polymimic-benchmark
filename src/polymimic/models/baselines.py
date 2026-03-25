from __future__ import annotations

"""Baseline retrieval methods used by the staged benchmark pipeline."""

import random

import numpy as np
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from .common import (
    CandidateResult,
    build_component_vocabulary,
    components_to_vector,
    row_components,
    row_float,
    row_string,
)


class RuleBasedBaseline:
    """Sample a family-matched training example when possible."""

    def __init__(self, train_records: pd.DataFrame, seed: int = 7) -> None:
        self.train_records = train_records.reset_index(drop=True)
        self.random = random.Random(seed)

    def predict_one(self, query: pd.Series) -> CandidateResult:
        same_family = self.train_records[
            self.train_records["family"] == query["family"]
        ]
        pool = same_family if not same_family.empty else self.train_records
        sample = pool.iloc[self.random.randrange(len(pool))]
        return CandidateResult(
            method="rule_based",
            query_id=row_string(query, "record_id"),
            candidate_id=row_string(sample, "record_id"),
            candidate_glycan=row_string(sample, "canonical_glycan"),
            score=0.0,
        )


class StringRetrievalBaseline:
    """Retrieve by character n-gram similarity over canonical strings."""

    def __init__(self, train_records: pd.DataFrame) -> None:
        self.train_records = train_records.reset_index(drop=True)
        self.vectorizer = TfidfVectorizer(analyzer="char", ngram_range=(2, 5))
        self.matrix = self.vectorizer.fit_transform(
            self.train_records["canonical_glycan"].astype(str).tolist()
        )

    def predict_one(self, query: pd.Series) -> CandidateResult:
        query_vector = self.vectorizer.transform(
            [row_string(query, "canonical_glycan")]
        )
        scores = cosine_similarity(query_vector, self.matrix)[0]
        index = int(np.argmax(scores))
        sample = self.train_records.iloc[index]
        return CandidateResult(
            method="string_retrieval",
            query_id=row_string(query, "record_id"),
            candidate_id=row_string(sample, "record_id"),
            candidate_glycan=row_string(sample, "canonical_glycan"),
            score=float(scores[index]),
        )


class GraphRetrievalBaseline:
    """Retrieve by simple numeric distance over derived structural features."""

    def __init__(self, train_records: pd.DataFrame) -> None:
        self.train_records = train_records.reset_index(drop=True)
        self.component_vocabulary = build_component_vocabulary(self.train_records)
        self.matrix = np.asarray(
            [
                components_to_vector(row_components(row), self.component_vocabulary)
                + [
                    row_float(row, "branch_count"),
                    row_float(row, "length"),
                    row_float(row, "mass"),
                ]
                for _, row in self.train_records.iterrows()
            ],
            dtype=float,
        )

    def predict_one(self, query: pd.Series) -> CandidateResult:
        query_vector = np.asarray(
            components_to_vector(row_components(query), self.component_vocabulary)
            + [
                row_float(query, "branch_count"),
                row_float(query, "length"),
                row_float(query, "mass"),
            ],
            dtype=float,
        )
        distances = np.linalg.norm(self.matrix - query_vector, axis=1)
        index = int(np.argmin(distances))
        sample = self.train_records.iloc[index]
        return CandidateResult(
            method="graph_retrieval",
            query_id=row_string(query, "record_id"),
            candidate_id=row_string(sample, "record_id"),
            candidate_glycan=row_string(sample, "canonical_glycan"),
            score=float(-distances[index]),
        )
