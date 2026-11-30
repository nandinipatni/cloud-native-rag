from fastapi import FastAPI, File, HTTPException, UploadFile
from pydantic import BaseModel, Field
from src.ingest import ingest_pdf
from src.rag import answer_question

app = FastAPI(title="Serverless RAG Document Intelligence API", version="0.1.0")

class QueryRequest(BaseModel):
    question: str = Field(min_length=1, max_length=4000)

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/upload")
async def upload(file: UploadFile = File(...)):
    if not file.filename or not file.filename.lower().endswith(".pdf"):
        raise HTTPException(status_code=400, detail="Only PDF uploads are supported")
    content = await file.read()
    if not content.startswith(b"%PDF"):
        raise HTTPException(status_code=400, detail="Uploaded file is not a valid PDF")
    try:
        return ingest_pdf(file.filename, content)
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc)) from exc

@app.post("/query")
def query(request: QueryRequest):
    try:
        return answer_question(request.question)
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc)) from exc
