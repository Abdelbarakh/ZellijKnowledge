import numpy as np
import pytest

from src.demo import demo_pdfs
from src.models import Passage
from src.repository import Repository
from src.retrieval import SearchIndex
from src.service import KnowledgeBase


def populated():
    kb = KnowledgeBase()
    for name, data in demo_pdfs():
        assert kb.ingest(name, data)
    return kb


@pytest.mark.parametrize("query,document,page", [
    ("quarantine batch", "Factory quality handbook.pdf", 1),
    ("root cause corrective action", "Factory quality handbook.pdf", 2),
    ("multifactor authentication", "IT security guide.pdf", 1),
    ("incident response audit logs", "IT security guide.pdf", 2),
    ("reorder inventory", "Warehouse operations.pdf", 1),
    ("shipment tracking", "Warehouse operations.pdf", 2),
])
def test_retrieval(query, document, page):
    hit = populated().search(query)[0]
    assert (hit.passage.document, hit.passage.page) == (document, page)


def test_unknown_query():
    assert populated().search("unicorns on saturn") == []


@pytest.mark.parametrize("query", ["", " ", "a" * 501])
def test_query_validation(query):
    with pytest.raises(ValueError):
        populated().search(query)


def test_duplicate_is_idempotent():
    kb = populated()
    for name, data in demo_pdfs():
        assert not kb.ingest(name, data)
    assert kb.repository.stats()[:2] == (3, 6)


def test_clear_invalidates_index():
    kb = populated()
    assert kb.search("quality")
    kb.clear()
    assert kb.search("quality") == []
    assert kb.repository.stats() == (0, 0, 0)


def test_remove_invalidates_index():
    kb = populated()
    assert kb.search("quarantine")
    digest = kb.repository.documents()[0][0]
    assert kb.remove(digest)
    assert not kb.search("quarantine")


def test_persistence_and_filename_safety(tmp_path):
    path = str(tmp_path / "kb.db")
    repo = Repository(path)
    _name, data = next(demo_pdfs())
    assert KnowledgeBase(repo).ingest("../../x'; DROP TABLE documents;--.pdf", data)
    repo.close()
    reopened = Repository(path)
    assert reopened.stats()[:2] == (1, 2)
    assert "DROP TABLE" in reopened.documents()[0][1]
    reopened.close()


class FakeEncoder:
    """Tests the vector integration, not real MiniLM quality."""
    def embed(self, texts):
        return [np.array([1., 0.]) if "login" in t or "authentication" in t else np.array([0., 1.])
                for t in texts]


def test_semantic_adapter_vector_ranking():
    passages = [Passage("security.pdf", 2, "multifactor authentication"), Passage("warehouse.pdf", 1, "inventory")]
    hits = SearchIndex(passages, FakeEncoder()).search("login")
    assert len(hits) == 1
    assert hits[0].passage.page == 2 and hits[0].score == pytest.approx(1.0)


def test_session_isolation():
    first = populated()
    other = KnowledgeBase()
    assert first.repository.stats()[0] == 3
    assert other.repository.stats()[0] == 0
