from fastapi import APIRouter

from app.llm.fake_llm import FakeLLMClient
from app.models.chat import ChatRequest, ChatResponse
from app.retriever.simple_retriever import SimpleRetriever
from app.services.chat_service import ChatService


router = APIRouter(
    prefix="/chat",
    tags=["Chat"],
)

retriever = SimpleRetriever()
llm_client = FakeLLMClient()

chat_service = ChatService(
    retriever=retriever,
    llm_client=llm_client,
)


@router.post(
    "",
    response_model=ChatResponse,
)
def chat(request: ChatRequest) -> ChatResponse:
    answer, sources = chat_service.ask(
        question=request.question,
    )

    return ChatResponse(
        answer=answer,
        sources=sources,
    )