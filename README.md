# AI RAG Demo

A basic AI Engineering portfolio project that demonstrates a simple Retrieval-Augmented Generation workflow using FastAPI, document retrieval, prompt building, and a fake LLM response layer.

## Project Overview

This project demonstrates the basic structure of a RAG-style AI application.

The goal is to understand how a user question can be processed through a backend service, matched with relevant document chunks, converted into a structured prompt, and passed to an LLM layer.

This project currently uses a fake LLM response for learning and testing purposes, so the full RAG flow can be verified without relying on an external LLM API.

## Tech Stack

- Python
- FastAPI
- Pytest
- Uvicorn
- Pydantic
- Service Layer
- Prompt Builder
- Embedding Retriever
- Fake LLM
- uv

## Project Structure

```text
ai-rag-demo/
├── app/
│   ├── api/
│   ├── llm/
│   ├── models/
│   ├── prompts/
│   ├── retriever/
│   ├── services/
│   ├── __init__.py
│   └── main.py
├── documents/
├── scripts/
├── tests/
├── .env
├── .env.example
├── .gitignore
├── README.md
└── requirements.txt
```

## Core Concept

The application follows this basic RAG flow:

```text
User Question
    ↓
FastAPI Endpoint
    ↓
Chat Service
    ↓
Retriever
    ↓
Relevant Context
    ↓
Prompt Builder
    ↓
Fake LLM
    ↓
Response
```

## Main Features

- Accepts user questions through a FastAPI endpoint
- Retrieves relevant document chunks
- Builds a prompt with question and context
- Sends the prompt to a fake LLM layer
- Returns a structured response
- Uses tests to verify retrieval and service behavior

## API Endpoint

Example endpoint:

```text
POST /chat
```

Example request:

```json
{
  "question": "What is RAG?"
}
```

Example response:

```json
{
  "answer": "This is a fake LLM response based on the retrieved context.",
  "context": []
}
```

## Local Setup

Create virtual environment:

```bash
uv venv --python 3.13
source .venv/bin/activate
```

Install dependencies:

```bash
uv pip install -r requirements.txt
```

Run the application:

```bash
uvicorn app.main:app --reload
```

Open Swagger UI:

```text
http://127.0.0.1:8000/docs
```

## Run Tests

```bash
.venv/bin/python -m pytest
```

Expected result:

```text
passed
```

## Key Design

### Service Layer

The service layer controls the main application flow.

It receives the user question, calls the retriever, builds the prompt, and gets the response from the LLM layer.

### Retriever

The retriever is responsible for finding relevant context from prepared document chunks.

This project uses a simplified retriever for learning purposes.

### Prompt Builder

The prompt builder combines the user question and retrieved context into a structured prompt.

### Fake LLM

The fake LLM layer allows the project to test the full RAG workflow without depending on an external LLM provider.

## Learning Goals

This project is designed to practice:

- FastAPI backend structure
- RAG application flow
- Service layer design
- Context retrieval
- Prompt construction
- API request and response design
- Pytest verification
- AI Engineering project organization

## Portfolio Value

This project shows the basic backend structure of a RAG-style AI application.

It demonstrates how an AI application can separate API routing, business logic, retrieval logic, prompt construction, and LLM response handling into clear modules.

## Next Improvements

Possible future improvements:

- Replace fake LLM with a real LLM API
- Add document loading
- Add chunking strategy
- Add embedding model
- Add vector database
- Add retrieval score threshold
- Add source citation in responses
- Add more complete API tests

## Portfolio Summary

This project is a basic AI Engineering portfolio project for learning the structure of a RAG application.

It focuses on the core flow from user question to retrieval, prompt building, and response generation.