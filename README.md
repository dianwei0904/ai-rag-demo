# AI RAG Knowledge Assistant

A modular FastAPI service that retrieves relevant NAS support knowledge through multilingual embeddings, builds a grounded prompt, and returns an answer with source titles. The project separates retrieval, prompt construction, orchestration, and LLM integration so each layer can be tested independently.

## What It Demonstrates

| Area | Implementation |
|---|---|
| API layer | FastAPI `POST /chat` endpoint |
| Retrieval | Multilingual sentence-transformer embeddings |
| Ranking | Normalized embedding similarity with `top_k` and minimum-score filtering |
| Prompt grounding | Knowledge context and response rules assembled before generation |
| LLM integration | Shared client interface with fake and OpenAI implementations |
| Validation | Retriever and API behavior covered by Pytest |

## Architecture

```text
Client
  ↓
FastAPI /chat
  ↓
ChatService
  ├── SimpleRetriever
  │     ├── Multilingual Embedding Model
  │     ├── Similarity Ranking
  │     └── Score Threshold / Top-K
  ├── Prompt Builder
  │     ├── System Rules
  │     ├── Retrieved Context
  │     └── User Question
  └── LLM Client
        ├── Fake LLM for deterministic execution
        └── OpenAI client adapter
  ↓
Answer + Source Titles
```

## Key Engineering Decisions

- `ChatService` coordinates the workflow without placing business logic inside the API route.
- `LLMClient` provides a common interface so the model provider can be replaced without changing the service layer.
- The retriever uses `paraphrase-multilingual-MiniLM-L12-v2` to support semantically similar Chinese and English queries.
- Embeddings are normalized, allowing similarity ranking through vector dot products.
- `top_k` limits returned context while `minimum_score` filters weak matches.
- The prompt requires answers to remain within retrieved knowledge and defines fallback behavior when context is missing.
- The API currently uses `FakeLLMClient` by default, keeping local execution and tests deterministic. An OpenAI client implementation is included for real-model integration.

## Tech Stack

Python · FastAPI · Pydantic · Sentence Transformers · NumPy · OpenAI API · Pytest · Uvicorn

## Project Structure

```text
ai-rag-demo/
├── app/
│   ├── api/
│   │   └── chat.py
│   ├── llm/
│   │   ├── base.py
│   │   ├── fake_llm.py
│   │   └── openai_client.py
│   ├── models/
│   ├── prompts/
│   │   └── prompt_builder.py
│   ├── retriever/
│   │   └── simple_retriever.py
│   ├── services/
│   │   └── chat_service.py
│   └── main.py
├── scripts/
├── tests/
│   ├── test_chat_api.py
│   └── test_retriever.py
├── .env.example
├── requirements.txt
└── README.md
```

## API Example

Endpoint:

```http
POST /chat
```

Request:

```json
{
  "question": "建立磁碟陣列前要注意什麼？"
}
```

Response structure:

```json
{
  "answer": "...",
  "sources": [
    "RAID 注意事項"
  ]
}
```

## Run Locally

Create a virtual environment and install dependencies:

```bash
python -m venv .venv
python -m pip install -r requirements.txt
```

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
python -m uvicorn app.main:app --reload
```

macOS / Linux:

```bash
source .venv/bin/activate
python -m uvicorn app.main:app --reload
```

Swagger UI:

```text
http://127.0.0.1:8000/docs
```

The embedding model is downloaded during the first execution.

## Run Tests

```bash
python -m pytest
```

The test suite covers retrieval relevance, ranking controls, API response behavior, and invalid request handling.

## OpenAI Configuration

The repository includes an OpenAI client adapter. Create `.env` from `.env.example` and set:

```env
OPENAI_API_KEY=your_api_key
```

The default `/chat` wiring still uses the fake client. Switching to the OpenAI implementation requires replacing the client dependency in the API composition code.

## Current Limitations

- Knowledge chunks are currently defined in code instead of loaded from external documents.
- No vector database is used; embeddings are held in memory.
- The default API path uses a fake LLM for deterministic output.
- Authentication, persistence, observability, and deployment configuration are not included.

## Portfolio Value

This project demonstrates practical RAG application design: multilingual semantic retrieval, context filtering, grounded prompt construction, provider-independent LLM integration, layered FastAPI architecture, and automated verification of AI workflow components.

## Interview Talking Points

- Why use embedding retrieval instead of keyword-only matching?
- What are the effects of changing `top_k` or `minimum_score`?
- Why is the LLM client represented by an interface?
- How does deterministic generation make automated testing easier?
- How would external document loading and a vector database change this architecture?
- How would you evaluate retrieval quality separately from answer quality?

## Resume Highlight

> Built a modular FastAPI RAG service using multilingual sentence-transformer embeddings, similarity-based retrieval, score filtering, grounded prompt construction, interchangeable LLM clients, and Pytest validation for retrieval and API behavior.
