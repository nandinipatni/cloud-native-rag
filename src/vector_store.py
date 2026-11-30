import json
from pathlib import Path
import faiss
import numpy as np
from src.config import get_settings

def _paths():
    s = get_settings()
    s.index_path.parent.mkdir(parents=True, exist_ok=True)
    s.chunks_path.parent.mkdir(parents=True, exist_ok=True)
    return s.index_path, s.chunks_path

def add_vectors(vectors: np.ndarray, chunks: list[dict]) -> None:
    index_path, metadata_path = _paths()
    if index_path.exists():
        index = faiss.read_index(str(index_path))
        with metadata_path.open(encoding="utf-8") as f:
            metadata = json.load(f)
    else:
        index = faiss.IndexFlatIP(vectors.shape[1])
        metadata = []
    if index.d != vectors.shape[1]:
        raise ValueError("Embedding dimension differs from existing FAISS index")
    index.add(np.ascontiguousarray(vectors, dtype=np.float32))
    metadata.extend(chunks)
    faiss.write_index(index, str(index_path))
    metadata_path.write_text(json.dumps(metadata, ensure_ascii=False, indent=2), encoding="utf-8")

def search(vector: np.ndarray, top_k: int) -> list[dict]:
    index_path, metadata_path = _paths()
    if not index_path.exists() or not metadata_path.exists():
        return []
    index = faiss.read_index(str(index_path))
    with metadata_path.open(encoding="utf-8") as f:
        metadata = json.load(f)
    if index.ntotal == 0:
        return []
    scores, ids = index.search(np.ascontiguousarray(vector, dtype=np.float32), min(top_k, index.ntotal))
    hits = []
    for score, idx in zip(scores[0], ids[0]):
        if idx >= 0 and idx < len(metadata):
            item = dict(metadata[idx])
            item["score"] = float(score)
            hits.append(item)
    return hits
