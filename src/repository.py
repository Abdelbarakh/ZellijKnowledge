"""Session-local SQLite metadata and passages; originals are not retained."""
import sqlite3
from threading import RLock

from .models import Document, Passage

MAX_DOCUMENTS = 15
MAX_TOTAL_CHUNKS = 1800


class CapacityError(ValueError):
    pass


class Repository:
    def __init__(self, path: str = ":memory:"):
        self._lock = RLock()
        self._db = sqlite3.connect(path, check_same_thread=False)
        self._db.execute("PRAGMA foreign_keys = ON")
        self._db.executescript("""
            CREATE TABLE IF NOT EXISTS documents (
                digest TEXT PRIMARY KEY, name TEXT NOT NULL, pages INTEGER NOT NULL
            );
            CREATE TABLE IF NOT EXISTS chunks (
                id INTEGER PRIMARY KEY, digest TEXT NOT NULL REFERENCES documents(digest)
                    ON DELETE CASCADE, page INTEGER NOT NULL, text TEXT NOT NULL
            );
            CREATE INDEX IF NOT EXISTS chunks_document ON chunks(digest);
        """)

    def exists(self, digest: str) -> bool:
        with self._lock:
            return self._db.execute(
                "SELECT 1 FROM documents WHERE digest=?", (digest,)
            ).fetchone() is not None

    def add(self, doc: Document) -> bool:
        with self._lock, self._db:
            if self.exists(doc.digest):
                return False
            docs, _, chunks = self.stats()
            if docs >= MAX_DOCUMENTS or chunks + len(doc.chunks) > MAX_TOTAL_CHUNKS:
                raise CapacityError("Knowledge base capacity reached.")
            self._db.execute("INSERT INTO documents VALUES (?, ?, ?)", (doc.digest, doc.name, doc.pages))
            self._db.executemany(
                "INSERT INTO chunks(digest,page,text) VALUES (?,?,?)",
                ((doc.digest, c.page, c.text) for c in doc.chunks),
            )
            return True

    def stats(self) -> tuple[int, int, int]:
        with self._lock:
            docs, pages = self._db.execute(
                "SELECT COUNT(*), COALESCE(SUM(pages),0) FROM documents"
            ).fetchone()
            chunks = self._db.execute("SELECT COUNT(*) FROM chunks").fetchone()[0]
            return docs, pages, chunks

    def documents(self) -> list[tuple[str, str, int]]:
        with self._lock:
            return self._db.execute(
                "SELECT digest,name,pages FROM documents ORDER BY rowid"
            ).fetchall()

    def passages(self) -> list[Passage]:
        with self._lock:
            rows = self._db.execute("""
                SELECT d.name,c.page,c.text FROM chunks c JOIN documents d
                ON c.digest=d.digest ORDER BY c.id
            """).fetchall()
            return [Passage(*row) for row in rows]

    def remove(self, digest: str) -> bool:
        with self._lock, self._db:
            return self._db.execute("DELETE FROM documents WHERE digest=?", (digest,)).rowcount > 0

    def clear(self) -> None:
        with self._lock, self._db:
            self._db.execute("DELETE FROM documents")

    def close(self) -> None:
        with self._lock:
            self._db.close()
