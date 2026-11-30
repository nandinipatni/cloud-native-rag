from google import genai
from src.config import get_settings
from src.embeddings import embed_texts
from src.vector_store import search

REFUSAL = "I don't have enough information in the provided documents to answer that."

def answer_question(question: str) -> dict:
    s = get_settings()
    query_vector = embed_texts([question])
    hits = search(query_vector, s.top_k)
    if not hits:
        return {"answer": REFUSAL, "sources": []}
    context = "\n\n".join(
        f"[chunk_id={h['chunk_id']} page={h['page']} filename={h['filename']}]\n{h['text']}"
        for h in hits
    )
    if not s.gemini_api_key:
        raise RuntimeError("Set GEMINI_API_KEY in .env")
    client = genai.Client(api_key=s.gemini_api_key)
    prompt = (
        "Answer the question using only the context below. If the context does not contain "
        f"the answer, respond exactly: {REFUSAL}\n\n"
        f"CONTEXT:\n{context}\n\nQUESTION: {question}"
    )
    response = client.models.generate_content(model=s.gemini_generation_model, contents=prompt)
    return {"answer": (response.text or "").strip(), "sources": hits}
