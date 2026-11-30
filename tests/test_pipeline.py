from src.ingest import chunk_page, extract_pages

def test_chunk_page_respects_size_and_overlap():
    chunks = chunk_page("abcdefghijklmnopqrstuvwxyz", size=10, overlap=2)
    assert chunks == ["abcdefghij", "ijklmnopqr", "qrstuvwxyz"]

def test_chunk_page_empty_text():
    assert chunk_page("", size=10, overlap=2) == []

def test_extract_pages_empty_pdf_bytes_raises():
    import pytest
    with pytest.raises(Exception):
        extract_pages(b"not a pdf")
