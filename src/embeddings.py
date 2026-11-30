import numpy as np
from google import genai
from src.config import get_settings

def _client():
    s = get_settings()
    if not s.gemini_api_key:
        raise RuntimeError("Set GEMINI_API_KEY in .env")
    return genai.Client(api_key=s.gemini_api_key)

def embed_texts(texts: list[str]) -> np.ndarray:
    s = get_settings()
    client = _client()
    vectors = []
    for text in texts:
        result = client.models.embed_content(
            model=s.gemini_embedding_model,
            contents=text,
        )
        vectors.append(result.embeddings[0].values)
    arr = np.asarray(vectors, dtype=np.float32)
    norms = np.linalg.norm(arr, axis=1, keepdims=True)
    norms[norms == 0] = 1.0
    return arr / norms
