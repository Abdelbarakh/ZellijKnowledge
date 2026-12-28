from dataclasses import dataclass


@dataclass(frozen=True)
class Chunk:
    page: int
    text: str


@dataclass(frozen=True)
class Document:
    digest: str
    name: str
    pages: int
    chunks: tuple[Chunk, ...]


@dataclass(frozen=True)
class Passage:
    document: str
    page: int
    text: str


@dataclass(frozen=True)
class SearchHit:
    passage: Passage
    score: float
