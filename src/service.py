from hashlib import sha256
from threading import RLock

from .pdf import MAX_BYTES, PDFError, PDFExtractor
from .repository import Repository
from .retrieval import Encoder, SearchIndex


class KnowledgeBase:
    def __init__(self, repository: Repository | None = None):
        self.repository = repository or Repository()
        self.extractor = PDFExtractor()
        self._lock = RLock()
        self._index = None
        self._encoder = None

    def ingest(self, name: str, data: bytes) -> bool:
        with self._lock:
            if not isinstance(data, bytes) or not 0 < len(data) <= MAX_BYTES:
                raise PDFError("PDF must be between 1 byte and 10 MiB.")
            if self.repository.exists(sha256(data).hexdigest()):
                return False
            added = self.repository.add(self.extractor.extract(name, data))
            if added:
                self._index = None
            return added

    def search(self, query: str, top_k: int = 5, encoder: Encoder | None = None):
        with self._lock:
            if self._index is None or self._encoder is not encoder:
                self._index = SearchIndex(self.repository.passages(), encoder)
                self._encoder = encoder
            return self._index.search(query, top_k)

    def remove(self, digest: str):
        with self._lock:
            removed = self.repository.remove(digest)
            if removed:
                self._index = None
            return removed

    def clear(self):
        with self._lock:
            self.repository.clear()
            self._index = None
            self._encoder = None
