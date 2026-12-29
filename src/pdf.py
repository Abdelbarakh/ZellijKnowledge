"""Bounded text-only PDF ingestion; this is not a PDF sandbox."""
from hashlib import sha256
from pathlib import PurePosixPath

import pymupdf as fitz

from .models import Chunk, Document

MAX_BYTES = 10 * 1024 * 1024
MAX_PAGES = 100
MAX_CHARS = 200_000
CHUNK_SIZE = 900
OVERLAP = 120
MAX_CHUNKS = 350


class PDFError(ValueError):
    """Safe, user-visible ingestion error."""


def clean_name(name: str) -> str:
    name = PurePosixPath(name.replace("\\", "/")).name
    return "".join(c for c in name if c.isprintable())[:150] or "document.pdf"


def chunks_for_page(text: str, page: int) -> list[Chunk]:
    text = " ".join(text.split())
    result = []
    step = CHUNK_SIZE - OVERLAP
    for start in range(0, len(text), step):
        result.append(Chunk(page, text[start : start + CHUNK_SIZE]))
        if start + CHUNK_SIZE >= len(text):
            break
    return result


class PDFExtractor:
    def extract(self, name: str, data: bytes) -> Document:
        if not isinstance(data, bytes) or not data or len(data) > MAX_BYTES:
            raise PDFError("PDF must be between 1 byte and 10 MiB.")
        if not data.startswith(b"%PDF-"):
            raise PDFError("This file is not a supported PDF.")
        chunks: list[Chunk] = []
        total_chars = 0
        try:
            with fitz.open(stream=data, filetype="pdf") as pdf:
                if pdf.needs_pass:
                    raise PDFError("Password-protected PDFs are not supported.")
                pages = pdf.page_count
                if not 1 <= pages <= MAX_PAGES:
                    raise PDFError("PDF must have 1–100 pages.")
                for page_number, page in enumerate(pdf, 1):
                    text = page.get_text("text", sort=True)
                    total_chars += len(text)
                    if total_chars > MAX_CHARS:
                        raise PDFError("Extracted text exceeds the document limit.")
                    chunks.extend(chunks_for_page(text, page_number))
                    if len(chunks) > MAX_CHUNKS:
                        raise PDFError("Document has too many text chunks.")
        except PDFError:
            raise
        except (RuntimeError, ValueError, OSError):
            raise PDFError("The PDF could not be read.") from None
        if not chunks:
            raise PDFError("No searchable text found. Scanned PDFs require OCR.")
        return Document(sha256(data).hexdigest(), clean_name(name), pages, tuple(chunks))
