# AI RAG Demo

A basic Retrieval-Augmented Generation demo project built with Python.

This project demonstrates how a simple RAG workflow can load documents, split content into chunks, retrieve relevant context, and generate a deterministic response through a mock LLM flow.

## Project Overview

This project is a beginner-friendly AI Engineering portfolio project.

The goal is to understand the core structure of a RAG system before connecting to a real LLM API or vector database.

The project focuses on:

- Document loading
- Text chunking
- Simple keyword-based retrieval
- Context assembly
- Mock answer generation
- Testable RAG workflow

## Tech Stack

- Python
- FastAPI
- Pytest
- Shell Script
- Git / GitHub

## RAG Workflow

```text
User Question
    ↓
Load Documents
    ↓
Split Text into Chunks
    ↓
Retrieve Relevant Chunks
    ↓
Build Context
    ↓
Generate Mock Answer
    ↓
Return Response
```

## Project Structure

```text
ai-rag-demo/
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── services/
│   │   ├── __init__.py
│   │   ├── document_loader.py
│   │   ├── text_chunker.py
│   │   ├── retriever.py
│   │   └── chat_service.py
│   └── models/
│       ├── __init__.py
│       └── schemas.py
├── documents/
│   └── sample.txt
├── scripts/
│   ├── check_env.sh
│   └── run_tests.sh
├── tests/
│   ├── __init__.py
│   └── test_retriever.py
├── .env.example
├── .gitignore
├── README.md
└── requirements.txt
```

## Key Concepts

### 1. Document Loading

The project reads local text documents from the `documents/` folder.

This simulates the first step of a RAG system, where external knowledge is loaded into the application.

### 2. Text Chunking

Loaded documents are split into smaller chunks.

Chunking helps the system retrieve only the most relevant parts of the source content instead of using the whole document at once.

### 3. Retrieval

The retriever searches for chunks related to the user question.

This project uses a simple deterministic retrieval method for learning purposes.

### 4. Context Assembly

Retrieved chunks are combined into a context block.

The context is then passed into the mock answer generation flow.

### 5. Mock LLM Response

This project does not require a real LLM API key.

Instead, it uses a mock response flow to make the RAG pipeline testable and repeatable.

## Local Setup

```bash
cd /Users/dianwei/Desktop/ai-rag-demo

python3 -m venv .venv
source .venv/bin/activate

pip install -r requirements.txt
```

## Environment Check

```bash
./scripts/check_env.sh
```

Expected result:

```text
Environment validation passed.
```

## Run Tests

```bash
./scripts/run_tests.sh
```

Expected result:

```text
passed
```

## Run FastAPI App

```bash
uvicorn app.main:app --reload
```

Then open:

```text
http://127.0.0.1:8000/docs
```

## API Endpoint

### POST `/chat`

Example request:

```json
{
  "question": "What is RAG?"
}
```

Example response:

```json
{
  "answer": "Mock answer based on retrieved context.",
  "context": [
    "Relevant retrieved chunk..."
  ]
}
```

## Test Scenarios

| Test Case | Purpose |
| --- | --- |
| Document loading test | Verify that local document content can be loaded |
| Chunking test | Verify that long text can be split into smaller chunks |
| Retrieval test | Verify that relevant chunks can be retrieved |
| Chat service test | Verify that the RAG flow can return a deterministic answer |

## Current Limitations

This project is intentionally simplified.

It does not include:

- Real LLM API integration
- Embedding model
- Vector database
- Semantic search
- Authentication
- Production deployment

These features can be added in later stages.

## QA / AI Engineering Value

This project demonstrates:

- Basic RAG workflow understanding
- Modular AI service design
- Testable retrieval logic
- Separation between API, service, and data layers
- Local document-based AI application structure
- Foundation for future LLM and vector database integration

## Portfolio Summary

This project is a basic AI RAG demo designed to explain the core flow of Retrieval-Augmented Generation.

It shows how local documents can be loaded, split into chunks, retrieved based on a user question, and used as context for answer generation.

The purpose is to build a clear foundation before moving to real LLM integration, embeddings, and vector databases.