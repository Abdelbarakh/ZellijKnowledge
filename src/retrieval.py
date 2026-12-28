"""Exact cosine retrieval for a bounded corpus, without a vector service."""
from typing import Protocol

import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer

from .models import Passage, SearchHit

MODEL = "sentence-transformers/all-MiniLM-L6-v2"
MAX_QUERY = 500


class Encoder(Protocol):
    def embed(self, texts: list[str]): ...


class MiniLMEncoder:
    """Optional ONNX MiniLM. Model download is public; texts stay local."""
    def __init__(self):
        from fastembed import TextEmbedding
        self._model = TextEmbedding(model_name=MODEL, threads=2)

    def embed(self, texts: list[str]):
        return list(self._model.embed(texts, batch_size=16))


def normalize(matrix: np.ndarray) -> np.ndarray:
    norms = np.linalg.norm(matrix, axis=1, keepdims=True)
    return np.divide(matrix, norms, out=np.zeros_like(matrix), where=norms > 0)


class SearchIndex:
    def __init__(self, passages: list[Passage], encoder: Encoder | None = None):
        self.passages = passages
        self.encoder = encoder
        self.vectorizer = None
        self.matrix = None
        if not passages:
            return
        texts = [p.text for p in passages]
        if encoder:
            vectors = np.asarray(list(encoder.embed(texts)), dtype=np.float32)
            if vectors.ndim != 2 or vectors.shape[0] != len(texts) or not np.isfinite(vectors).all():
                raise ValueError("Invalid embedding output.")
            self.matrix = normalize(vectors)
        else:
            self.vectorizer = TfidfVectorizer(
                lowercase=True, ngram_range=(1, 2), max_features=30_000,
                token_pattern=r"(?u)\b\w+\b", sublinear_tf=True
            )
            try:
                self.matrix = self.vectorizer.fit_transform(texts)
            except ValueError:
                self.matrix = None

    def search(self, query: str, top_k: int = 5) -> list[SearchHit]:
        query = query.strip()
        if not query or len(query) > MAX_QUERY or not 1 <= top_k <= 10:
            raise ValueError("Enter a query of 1–500 characters and 1–10 results.")
        if self.matrix is None:
            return []
        if self.encoder:
            vectors = np.asarray(list(self.encoder.embed([query])), dtype=np.float32)
            if vectors.shape != (1, self.matrix.shape[1]) or not np.isfinite(vectors).all():
                raise ValueError("Invalid query embedding.")
            scores = self.matrix @ normalize(vectors)[0]
            threshold = 0.25  # heuristic, not calibrated confidence
        else:
            vector = self.vectorizer.transform([query])
            scores = (self.matrix @ vector.T).toarray().ravel()
            threshold = 0.0
        order = np.argsort(-scores, kind="stable")
        return [SearchHit(self.passages[i], float(scores[i])) for i in order[:top_k]
                if scores[i] > threshold]
