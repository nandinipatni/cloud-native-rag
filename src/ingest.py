from datetime import datetime, timezone
from uuid import uuid4
from pypdf import PdfReader
from src.aws_clients import s3_client, dynamodb_table
from src.config import get_settings
from src.embeddings import embed_texts
from src.vector_store import add_vectors

def extract_pages(pdf_bytes: bytes) -> list[dict]:
    import io
    reader = PdfReader(io.BytesIO(pdf_bytes))
    pages = []
    for page_num, page in enumerate(reader.pages, start=1):
        text = (page.extract_text() or "").strip()
        if text:
            pages.append({"page": page_num, "text": text})
    return pages

def chunk_page(text: str, size: int, overlap: int) -> list[str]:
    if size <= 0 or overlap < 0 or overlap >= size:
        raise ValueError("Require size > overlap >= 0")
    chunks = []
    start = 0
    while start < len(text):
        part = text[start:start + size].strip()
        if part:
            chunks.append(part)
        if start + size >= len(text):
            break
        start += size - overlap
    return chunks

def ingest_pdf(filename: str, pdf_bytes: bytes) -> dict:
    s = get_settings()
    doc_id = str(uuid4())
    safe_name = filename.replace("/", "_").replace("\\", "_")
    key = f"uploads/{doc_id}_{safe_name}"
    s3_client().put_object(Bucket=s.s3_bucket, Key=key, Body=pdf_bytes, ContentType="application/pdf")

    pages = extract_pages(pdf_bytes)
    chunks = []
    for page in pages:
        for chunk_id, text in enumerate(chunk_page(page["text"], s.chunk_size, s.chunk_overlap), start=1):
            chunks.append({
                "doc_id": doc_id, "chunk_id": chunk_id, "filename": filename,
                "page": page["page"], "text": text,
            })
    if chunks:
        vectors = embed_texts([c["text"] for c in chunks])
        add_vectors(vectors, chunks)

    record = {
        "doc_id": doc_id, "filename": filename, "s3_key": key,
        "status": "INDEXED", "page_count": len(pages),
        "chunk_count": len(chunks), "vector_count": len(chunks),
        "timestamp": int(datetime.now(timezone.utc).timestamp()),
    }
    dynamodb_table().put_item(Item=record)
    return record
