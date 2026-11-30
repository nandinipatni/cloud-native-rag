# Cloud-Native RAG & Document Intelligence Platform

**An AI-powered document intelligence system built with Retrieval-Augmented Generation (RAG), vector search, hybrid retrieval, and cloud-native infrastructure.**

> Transform unstructured documents into searchable, contextual knowledge using modern AI and cloud engineering.

---

## Overview

The Cloud-Native RAG & Document Intelligence Platform is a project focused on building a scalable document question-answering system that combines Large Language Models (LLMs), semantic search, vector databases, and cloud-native infrastructure.

The platform is designed to allow users to upload PDF documents, process and index their contents, and ask natural-language questions. Instead of relying solely on an LLM's pretrained knowledge, the system retrieves relevant information from uploaded documents and uses that information to generate context-aware, grounded responses.

The architecture is designed around modular components for document ingestion, embedding generation, retrieval, answer generation, and cloud-based storage.

The project is being developed with a local-first approach, using AWS-compatible services through LocalStack to enable infrastructure development and testing without requiring paid cloud resources.

## Key Objectives

- Build an end-to-end Retrieval-Augmented Generation pipeline.
- Implement document extraction, preprocessing, and intelligent text chunking.
- Generate semantic embeddings for document representation.
- Enable efficient similarity-based document retrieval.
- Explore hybrid retrieval combining semantic and keyword search.
- Generate context-aware responses using LLMs.
- Design asynchronous document-processing workflows.
- Provision infrastructure using Terraform.
- Establish automated testing and retrieval evaluation.

---

## System Architecture

The platform follows a modular architecture separating ingestion, storage, retrieval, and generation.

### High-level architecture

```mermaid
flowchart TB
    U["User"] --> API["FastAPI Backend"]

    API --> UPLOAD["Document Upload"]
    UPLOAD --> INGEST["Document Ingestion Pipeline"]

    INGEST --> EXTRACT["PDF Text Extraction"]
    EXTRACT --> CHUNK["Text Chunking"]
    CHUNK --> EMBED["Embedding Generation"]

    EMBED --> VECTOR["FAISS Vector Index"]
    CHUNK --> META["Document Metadata"]

    INGEST --> STORAGE["Object Storage (S3)"]
    META --> DB["DynamoDB"]

    Q["User Query"] --> API
    API --> RETRIEVE["Retrieval Engine"]
    RETRIEVE --> VECTOR
    VECTOR --> CONTEXT["Relevant Context"]
    CONTEXT --> LLM["Gemini LLM"]
    LLM --> ANSWER["Grounded Response"]
    ANSWER --> U
```

### Architecture components

| Component | Responsibility | Technology |
|---|---|---|
| API layer | Handles document uploads and queries | FastAPI |
| Document extraction | Extracts text from PDFs | pypdf |
| Chunking | Splits documents into overlapping chunks | Python |
| Embedding generation | Converts text into vector representations | Gemini Embeddings |
| Vector retrieval | Performs similarity search | FAISS |
| Language model | Generates contextual responses | Gemini |
| Object storage | Stores uploaded documents | S3-compatible storage |
| Metadata storage | Stores document metadata | DynamoDB |
| Infrastructure | Provisions cloud resources | Terraform |
| Local cloud environment | Emulates AWS services | LocalStack |

---

## Document Ingestion Pipeline

The ingestion pipeline transforms raw PDF documents into searchable knowledge.

```mermaid
flowchart TD
    A["PDF Upload"] --> B["PDF Text Extraction"]
    B --> C["Page-wise Text Processing"]
    C --> D["Overlapping Chunk Generation"]
    D --> E["Embedding Generation"]
    E --> F["Vector Normalization"]
    F --> G["FAISS Indexing"]
    G --> H["Metadata Storage"]
    G --> I["Document Search Ready"]
```

### Processing workflow

1. **Document Upload:** The user submits a PDF through the API.
2. **Text Extraction:** Text is extracted while preserving page information.
3. **Chunking:** Extracted text is divided into smaller overlapping segments.
4. **Embedding Generation:** Text chunks are converted into numerical vector representations.
5. **Vector Indexing:** Embeddings are indexed using FAISS.
6. **Metadata Management:** Document identifiers, page information, and chunk metadata are maintained.

The initial configuration uses a chunk size of 700 characters and an overlap of 120 characters. These parameters can be tuned through evaluation.

---

## Retrieval-Augmented Generation (RAG)

The RAG pipeline retrieves relevant document content before generating a response.

```mermaid
sequenceDiagram
    actor User
    participant API as FastAPI
    participant Embed as Embedding Model
    participant FAISS as Vector Store
    participant LLM as Gemini

    User->>API: Submit natural-language query
    API->>Embed: Generate query embedding
    Embed-->>API: Query vector
    API->>FAISS: Similarity search
    FAISS-->>API: Relevant document chunks
    API->>LLM: Query + retrieved context
    LLM-->>API: Contextual response
    API-->>User: Answer with source references
```

### Retrieval workflow

- Convert the user query into an embedding.
- Retrieve the most relevant document chunks.
- Construct a context containing the retrieved information.
- Provide the context and question to the language model.
- Generate a response grounded in the retrieved information.
- Return relevant source references and page information.

The system is designed to avoid unsupported answers when the retrieved documents do not contain sufficient evidence.

---

## Advanced Retrieval — Development Roadmap

Beyond basic vector similarity search, the project is designed to explore hybrid retrieval.

```mermaid
flowchart TD
    Q["User Query"] --> S["Semantic Search"]
    Q --> B["BM25 Keyword Search"]

    S --> R["Reciprocal Rank Fusion"]
    B --> R

    R --> RR["Cross-Encoder Reranking"]
    RR --> C["Top Relevant Chunks"]
    C --> G["LLM Context Generation"]
    G --> A["Grounded Answer"]
```

Planned improvements include:

- **BM25:** Keyword-based information retrieval.
- **Hybrid Search:** Combining semantic and lexical retrieval.
- **Reciprocal Rank Fusion:** Combining rankings from multiple retrieval systems.
- **Cross-Encoder Reranking:** Improving relevance through query-document interaction.

These are planned extensions, not claims of currently completed functionality.

---

## Event-Driven Processing — Planned Architecture

The platform is designed to support asynchronous document ingestion through a queue-based architecture.

```mermaid
flowchart TD
    U["User Upload"] --> API["FastAPI"]
    API --> S3["Amazon S3"]
    API --> SQS["Amazon SQS"]
    SQS --> W["Ingestion Worker"]
    W --> E["PDF Extraction"]
    E --> EMB["Embedding Generation"]
    EMB --> V["Vector Index"]
    W --> DB["DynamoDB"]
    SQS -.-> DLQ["Dead Letter Queue"]
```

The planned architecture includes:

- Queue-based document processing.
- Background ingestion workers.
- Retry handling.
- Dead-letter queues.
- Idempotent document processing.
- Document processing status tracking.

---

## Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Backend | FastAPI, Uvicorn |
| Generative AI | Google Gemini |
| Embeddings | Gemini Embedding API |
| Vector Database | FAISS |
| Document Processing | pypdf |
| Cloud SDK | boto3 |
| Cloud Services | S3, DynamoDB, SQS |
| Local AWS Emulation | LocalStack |
| Infrastructure as Code | Terraform |
| Containerization | Docker, Docker Compose |
| Testing | pytest, moto |
| Version Control | Git, GitHub |
| CI/CD | GitHub Actions |

---

## Project Structure

```text
cloud-native-rag/
│
├── .github/
│   └── workflows/
│       └── ci.yml
│
├── data/
│   └── eval_dataset.json
│
├── infra/
│   ├── main.tf
│   └── variables.tf
│
├── src/
│   ├── __init__.py
│   ├── api.py
│   ├── aws_clients.py
│   ├── config.py
│   ├── embeddings.py
│   ├── ingest.py
│   ├── rag.py
│   └── vector_store.py
│
├── tests/
│   └── test_pipeline.py
│
├── .env.example
├── .gitignore
├── docker-compose.yml
├── eval.py
├── requirements.txt
└── README.md
```

---

## API Design

The initial API interface is designed around three primary endpoints.

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/health` | Check API health |
| POST | `/upload` | Upload and process a PDF |
| POST | `/query` | Query indexed document content |

### Example API requests

**Health check**

```http
GET /health
```

**Upload document**

```http
POST /upload
Content-Type: multipart/form-data
```

**Query document**

```json
{
  "question": "What are the key findings in this document?"
}
```

The exact response schemas will be documented as the API implementation is finalized.

---

## Evaluation Strategy

The project includes an evaluation framework intended to measure retrieval quality and answer reliability.

| Metric | Purpose |
|---|---|
| Recall@K | Measures whether relevant chunks appear in retrieved results |
| Precision@K | Measures relevance among retrieved chunks |
| Mean Reciprocal Rank | Evaluates ranking quality |
| nDCG | Measures ranking quality with graded relevance |
| Groundedness | Evaluates whether responses are supported by retrieved context |
| Citation Accuracy | Checks source-reference correctness |
| Refusal Rate | Measures appropriate refusal when evidence is insufficient |
| Query Latency | Measures response performance |

The evaluation framework will be expanded as the retrieval pipeline develops.

---

## Local Development Setup

### Prerequisites

- Python
- Git
- Docker Desktop
- Terraform
- Google AI Studio API key for Gemini-powered operations

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/cloud-native-rag.git
cd cloud-native-rag
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it on Windows:

```cmd
.venv\Scripts\activate
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Configure environment variables

Create a local `.env` file using `.env.example` as the template.

Configure the required values:

```env
GEMINI_API_KEY=your_api_key
GEMINI_EMBEDDING_MODEL=gemini-embedding-001
GEMINI_GENERATION_MODEL=gemini-2.5-flash

AWS_REGION=us-east-1
AWS_ACCESS_KEY_ID=test
AWS_SECRET_ACCESS_KEY=test
AWS_ENDPOINT_URL=http://localhost:4566

S3_BUCKET=serverless-rag-docs
DYNAMODB_TABLE=rag-document-metadata

CHUNK_SIZE=700
CHUNK_OVERLAP=120
TOP_K=5
```

For LocalStack, configure `LOCALSTACK_AUTH_TOKEN` separately in the private `.env` file.

**Never commit `.env` or API credentials to GitHub.**

### 5. Start local infrastructure

Once Docker Desktop and LocalStack are operational:

```bash
docker compose up -d
```

### 6. Run automated tests

```bash
python -m pytest -v
```

### 7. Start the API

```bash
uvicorn src.api:app --reload
```

API documentation will be available at:

```text
http://127.0.0.1:8000/docs
```

---

## Security and Cost Considerations

- Credentials are stored in environment variables rather than source code.
- `.env` is excluded through `.gitignore`.
- Local AWS-compatible infrastructure is used for development.
- Terraform is used to define infrastructure declaratively.
- No production AWS deployment is claimed by this repository.
- External Gemini API usage may incur charges depending on current quotas and pricing; local infrastructure alone does not make external API calls free.

---


## Author

Developed as an independent AI/ML and cloud engineering project.

**Focus Areas:** Generative AI · Retrieval-Augmented Generation · Information Retrieval · Cloud Infrastructure · Backend Engineering · MLOps

---

*Built to explore the intersection of AI engineering and cloud-native systems.*