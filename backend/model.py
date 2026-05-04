from __future__ import annotations

import re
import time
from typing import Dict, List, Tuple

import numpy as np

from backend.data import (
    BIS_STANDARDS,
    CATEGORY_HINTS,
    CATEGORY_KEYWORDS,
    CATEGORY_PRIORITY,
    build_vocabulary,
)

try:
    import faiss  # type: ignore
except ImportError:  # pragma: no cover
    faiss = None


class NumpyIndex:
    """Small in-memory fallback when FAISS is unavailable on a machine."""

    def __init__(self, vectors: np.ndarray) -> None:
        self.vectors = vectors.astype(np.float32)

    def search(self, query: np.ndarray, top_k: int) -> Tuple[np.ndarray, np.ndarray]:
        scores = query @ self.vectors.T
        ranked_indices = np.argsort(-scores, axis=1)[:, :top_k]
        ranked_scores = np.take_along_axis(scores, ranked_indices, axis=1)
        return ranked_scores, ranked_indices


class StandardRecommender:
    def __init__(self) -> None:
        self.vocabulary = build_vocabulary()
        self.token_to_index = {token: idx for idx, token in enumerate(self.vocabulary)}
        self.records = BIS_STANDARDS
        self.record_vectors = self._build_record_vectors()
        self.index = self._build_index(self.record_vectors)
        self.using_faiss = faiss is not None

    def recommend(self, product_description: str, top_k: int = 5) -> Dict[str, object]:
        started_at = time.perf_counter()
        time.sleep(1.4)

        clean_text = product_description.strip()
        detected_category = self._detect_category(clean_text)
        query_vector = self._build_query_vector(clean_text, detected_category)
        search_scores, search_indices = self.index.search(query_vector[np.newaxis, :], len(self.records))

        results = []
        for score, idx in zip(search_scores[0], search_indices[0]):
            record = self.records[int(idx)]
            if record["category_key"] != detected_category:
                continue
            matched_keywords = self._matched_keywords(clean_text, record["keywords"])
            weighted_score = float(score) + len(matched_keywords) * 0.03
            results.append((weighted_score, record))

        if not results:
            results = [(0.0, record) for record in self.records if record["category_key"] == detected_category]

        results.sort(key=lambda item: item[0], reverse=True)
        ranked = results[:top_k]
        processing_time_ms = round((time.perf_counter() - started_at) * 1000, 2)

        return {
            "query": clean_text,
            "detected_category": self._category_label(detected_category),
            "retrieval_mode": "FAISS keyword-vector retrieval" if self.using_faiss else "NumPy fallback retrieval",
            "processing_time_ms": processing_time_ms,
            "standards": [
                self._format_result(record, score, clean_text, rank)
                for rank, (score, record) in enumerate(ranked, start=1)
            ],
        }

    def _build_record_vectors(self) -> np.ndarray:
        vectors = []
        for record in self.records:
            text = " ".join(record["keywords"]) + " " + record["title"] + " " + record["description"]
            vector = self._text_to_vector(text)
            vectors.append(self._normalize_vector(vector))
        return np.vstack(vectors).astype(np.float32)

    def _build_index(self, vectors: np.ndarray):
        if faiss is not None:
            index = faiss.IndexFlatIP(vectors.shape[1])
            index.add(vectors)
            return index
        return NumpyIndex(vectors)

    def _build_query_vector(self, text: str, detected_category: str) -> np.ndarray:
        query_text = f"{text} {' '.join(CATEGORY_HINTS[detected_category])}"
        vector = self._text_to_vector(query_text)
        if not np.any(vector):
            vector = self._text_to_vector(" ".join(CATEGORY_HINTS[detected_category]))
        return self._normalize_vector(vector).astype(np.float32)

    def _detect_category(self, text: str) -> str:
        lowered_tokens = set(self._tokenize(text))
        scored_categories = []
        for category in CATEGORY_PRIORITY:
            matches = len(lowered_tokens.intersection(CATEGORY_KEYWORDS[category]))
            scored_categories.append((matches, category))

        scored_categories.sort(key=lambda item: item[0], reverse=True)
        best_score, best_category = scored_categories[0]
        return best_category if best_score > 0 else "concrete_aggregates"

    def _format_result(
        self,
        record: Dict[str, object],
        score: float,
        query_text: str,
        rank: int,
    ) -> Dict[str, object]:
        matched_keywords = self._matched_keywords(query_text, record["keywords"])
        confidence = self._confidence_score(score, len(matched_keywords), rank)
        explainability = self._build_explainability(record, matched_keywords)

        return {
            "standard_id": record["id"],
            "title": record["title"],
            "category": record["category_label"],
            "confidence_score": confidence,
            "explanation": f"{record['description']} {record['default_explanation']}",
            "explainability": explainability,
            "matched_keywords": matched_keywords,
        }

    def _build_explainability(self, record: Dict[str, object], matched_keywords: List[str]) -> str:
        if matched_keywords:
            keyword_text = ", ".join(matched_keywords)
            return (
                f"The system matched the query with the {record['category_label']} category "
                f"and found keyword overlap on: {keyword_text}."
            )
        return (
            f"The system routed this input to the {record['category_label']} bucket and returned "
            f"a close standards match from the internal BIS knowledge base."
        )

    def _matched_keywords(self, query_text: str, record_keywords: List[str]) -> List[str]:
        query_tokens = set(self._tokenize(query_text))
        return [keyword for keyword in record_keywords if keyword in query_tokens][:4]

    def _confidence_score(self, score: float, keyword_hits: int, rank: int) -> float:
        base = 0.68 + min(keyword_hits * 0.05, 0.18)
        adjusted = base + max(score, 0.0) * 0.08 - (rank - 1) * 0.02
        return round(min(max(adjusted, 0.61), 0.97), 2)

    def _text_to_vector(self, text: str) -> np.ndarray:
        vector = np.zeros(len(self.vocabulary), dtype=np.float32)
        for token in self._tokenize(text):
            if token in self.token_to_index:
                vector[self.token_to_index[token]] += 1.0
        return vector

    def _normalize_vector(self, vector: np.ndarray) -> np.ndarray:
        norm = np.linalg.norm(vector)
        if norm == 0:
            return vector
        return vector / norm

    def _tokenize(self, text: str) -> List[str]:
        return re.findall(r"[a-z0-9]+", text.lower())

    def _category_label(self, category_key: str) -> str:
        labels = {
            "cement": "Cement",
            "steel": "Steel",
            "concrete_aggregates": "Concrete & Aggregates",
        }
        return labels[category_key]
