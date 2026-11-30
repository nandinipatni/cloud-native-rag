import json
import os
import requests
from src.config import get_settings
from src.rag import answer_question, REFUSAL
from src.embeddings import embed_texts
from src.vector_store import search

def judge_groundedness(question: str, answer: str, context: str) -> int:
    from google import genai
    s = get_settings()
    client = genai.Client(api_key=s.gemini_api_key)
    prompt = (
        "Judge whether the answer is fully supported by the context. Reply only 1 if supported, "
        "otherwise 0.\n"
        f"QUESTION: {question}\nANSWER: {answer}\nCONTEXT: {context}"
    )
    result = client.models.generate_content(model=s.gemini_generation_model, contents=prompt)
    return int((result.text or "").strip()[:1] == "1")

def main():
    dataset_path = "data/eval_dataset.json"
    with open(dataset_path, encoding="utf-8") as f:
        dataset = json.load(f)
    s = get_settings()
    hits = grounded = refusals = answerable_count = unanswerable_count = 0
    for item in dataset:
        question = item["question"]
        if question.startswith("Replace this"):
            continue
        answerable = bool(item["answerable"])
        if answerable:
            answerable_count += 1
            retrieved = search(embed_texts([question]), s.top_k)
            if any(h["page"] == item.get("expected_page") for h in retrieved):
                hits += 1
        else:
            unanswerable_count += 1
        result = answer_question(question)
        if result["answer"].strip() == REFUSAL:
            refusals += 1
        context = "\n".join(h["text"] for h in result["sources"])
        if answerable:
            grounded += judge_groundedness(question, result["answer"], context)
    print(json.dumps({
        "retrieval_hit_rate_at_k": hits / answerable_count if answerable_count else None,
        "groundedness_rate": grounded / answerable_count if answerable_count else None,
        "refusal_rate_unanswerable": refusals / unanswerable_count if unanswerable_count else None,
        "answerable_count": answerable_count,
        "unanswerable_count": unanswerable_count
    }, indent=2))

if __name__ == "__main__":
    main()
