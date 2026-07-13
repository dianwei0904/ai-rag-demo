from fastapi import FastAPI

from app.api.chat import router as chat_router


app = FastAPI(
    title="AI RAG Demo",
    description="FastAPI 與 RAG 分層架構示範",
    version="1.0.0",
)

app.include_router(chat_router)


@app.get("/health")
def health_check() -> dict[str, str]:
    return {
        "status": "ok",
    }