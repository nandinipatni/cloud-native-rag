from functools import lru_cache
from pathlib import Path
from pydantic_settings import BaseSettings, SettingsConfigDict

ROOT = Path(__file__).resolve().parents[1]

class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=ROOT / ".env", extra="ignore")

    gemini_api_key: str = ""
    gemini_embedding_model: str = "gemini-embedding-001"
    gemini_generation_model: str = "gemini-2.5-flash"
    aws_region: str = "us-east-1"
    aws_access_key_id: str = "test"
    aws_secret_access_key: str = "test"
    aws_endpoint_url: str | None = "http://localhost:4566"
    s3_bucket: str = "serverless-rag-docs"
    dynamodb_table: str = "rag-document-metadata"
    faiss_index_path: str = "data/faiss_index/index.faiss"
    metadata_path: str = "data/faiss_index/metadata.json"
    chunk_size: int = 700
    chunk_overlap: int = 120
    top_k: int = 5

    @property
    def index_path(self) -> Path:
        return ROOT / self.faiss_index_path

    @property
    def chunks_path(self) -> Path:
        return ROOT / self.metadata_path

@lru_cache
def get_settings() -> Settings:
    return Settings()
