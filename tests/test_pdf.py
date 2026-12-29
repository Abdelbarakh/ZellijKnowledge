import pymupdf as fitz
import pytest

from src.demo import demo_pdfs
from src.pdf import MAX_BYTES, MAX_PAGES, PDFError, PDFExtractor, chunks_for_page


def test_page_provenance():
    name, data = next(demo_pdfs())
    document = PDFExtractor().extract(name, data)
    assert document.pages == 2
    assert {chunk.page for chunk in document.chunks} == {1, 2}
    assert "quarantine" in document.chunks[0].text


@pytest.mark.parametrize("data", [b"", b"not a pdf", b"%PDF-1.7\ntruncated"])
def test_invalid_pdf(data):
    with pytest.raises(PDFError):
        PDFExtractor().extract("bad.pdf", data)


def test_size_limit():
    with pytest.raises(PDFError):
        PDFExtractor().extract("big.pdf", b"x" * (MAX_BYTES + 1))


def test_page_limit():
    with fitz.open() as pdf:
        for _ in range(MAX_PAGES + 1):
            pdf.new_page()
        data = pdf.tobytes()
    with pytest.raises(PDFError, match="pages"):
        PDFExtractor().extract("large.pdf", data)


def test_blank_pdf():
    with fitz.open() as pdf:
        pdf.new_page()
        data = pdf.tobytes()
    with pytest.raises(PDFError, match="No searchable text"):
        PDFExtractor().extract("blank.pdf", data)


def test_password_protected():
    with fitz.open() as pdf:
        pdf.new_page().insert_text((50, 50), "secret")
        data = pdf.tobytes(encryption=fitz.PDF_ENCRYPT_AES_256, owner_pw="owner123", user_pw="user123")
    with pytest.raises(PDFError, match="Password"):
        PDFExtractor().extract("encrypted.pdf", data)


def test_chunk_overlap_and_bounds():
    text = "a" * 2500
    chunks = chunks_for_page(text, 3)
    assert all(0 < len(c.text) <= 900 and c.page == 3 for c in chunks)
    assert chunks[0].text[-120:] == chunks[1].text[:120]
