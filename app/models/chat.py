from pydantic import BaseModel, Field


class ChatRequest(BaseModel):
    question: str = Field(
        ...,
        min_length=1,
        description="使用者輸入的問題",
        examples=["如何建立 RAID？"],
    )


class ChatResponse(BaseModel):
    answer: str
    sources: list[str]