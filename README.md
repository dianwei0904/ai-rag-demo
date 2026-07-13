# AI RAG Demo

A minimal Retrieval-Augmented Generation project built with FastAPI, Sentence Transformers, and pytest.

This project demonstrates how a FastAPI application coordinates the complete RAG workflow:

```text
User Request
    ↓
FastAPI
    ↓
ChatService
    ↓
Embedding Retriever
    ↓
Prompt Builder
    ↓
Fake LLM
    ↓
API Response
```

## Project Goals

This project demonstrates:

- FastAPI request and response handling
- Service-layer orchestration
- Semantic retrieval using Embeddings
- Top-K retrieval and similarity thresholds
- Prompt context construction
- Fallback behavior when no relevant knowledge is found
- API and Retriever automated testing
- Fixed environment and test execution scripts

## Current Implementation

The current version includes:

- Real multilingual Embedding retrieval
- In-memory document chunks
- Cosine similarity through normalized vector dot products
- Configurable `top_k`
- Configurable minimum similarity score
- Cached Embedding model and Chunk vectors
- Simulated LLM response generation

The LLM layer currently uses `FakeLLMClient`.

It does not yet call an external LLM API.

## Project Structure

```text
ai-rag-demo/
├── app/
│   ├── api/
│   │   └── chat.py
│   ├── llm/
│   │   └── fake_llm.py
│   ├── models/
│   │   └── chat.py
│   ├── prompts/
│   │   └── prompt_builder.py
│   ├── retriever/
│   │   └── simple_retriever.py
│   ├── services/
│   │   └── chat_service.py
│   └── main.py
├── scripts/
│   ├── check_env.sh
│   ├── run_tests.sh
│   └── test_embedding.py
├── tests/
│   ├── test_chat_api.py
│   └── test_retriever.py
├── .gitignore
├── README.md
└── requirements.txt
```

## Architecture Responsibilities

### FastAPI

Handles external HTTP requests and responses.

### ChatService

Coordinates the internal RAG workflow:

```text
Retrieval
→ Augmentation
→ Generation
```

### Retriever

Converts questions and document chunks into semantic vectors, compares their similarity, and returns matching chunks.

### Prompt Builder

Combines:

- System rules
- Retrieved knowledge context
- User question

### Fake LLM

Simulates the Generation stage without requiring an external API key.

## Environment

Recommended Python version:

```text
Python 3.12
```

Create the virtual environment:

```bash
uv python install 3.12
uv venv --python 3.12 .venv
```

Activate it:

```bash
source .venv/bin/activate
```

Install dependencies:

```bash
uv pip install -r requirements.txt
```

## Environment Check

Run:

```bash
./scripts/check_env.sh
```

The script verifies:

- Project virtual environment
- Python executable
- Python version
- Required package imports

## Run the API

```bash
.venv/bin/python -m uvicorn app.main:app --reload
```

Open Swagger UI:

```text
http://127.0.0.1:8000/docs
```

## API Endpoints

### Health Check

```http
GET /health
```

Expected response:

```json
{
  "status": "ok"
}
```

### Chat

```http
POST /chat
```

Example request:

```json
{
  "question": "如何建立磁碟陣列？"
}
```

Example response:

```json
{
  "answer": "建立 RAID 的方式如下……",
  "sources": [
    "RAID 注意事項",
    "RAID 建立流程"
  ]
}
```

When no relevant knowledge is found:

```json
{
  "answer": "目前知識庫沒有相關資訊。",
  "sources": []
}
```

## Run Tests

Use the fixed test entry point:

```bash
./scripts/run_tests.sh
```

Current test coverage includes:

- Health endpoint
- RAID knowledge retrieval
- FTP knowledge retrieval
- No-context fallback
- Empty-question validation
- Similarity threshold behavior
- Top-K limits
- API response sources

Expected result:

```text
8 passed
```

## Embedding Model

This project uses:

```text
sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2
```

The model converts text into 384-dimensional vectors for multilingual semantic similarity comparison.

## Current Limitations

- Knowledge chunks are currently defined directly in Python
- No PDF or document ingestion pipeline
- No persistent Vector Database
- No real LLM API integration
- Similarity threshold still requires evaluation with a larger dataset
- Retrieved source order depends on semantic similarity scores

## Planned Improvements

- Load knowledge from external documents
- Add document chunking
- Add a persistent Vector Database
- Integrate a real LLM provider
- Add prompt and service-layer unit tests
- Add retrieval evaluation datasets
- Add CI/CD execution