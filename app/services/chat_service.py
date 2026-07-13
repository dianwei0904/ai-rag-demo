from app.llm.fake_llm import FakeLLMClient
from app.prompts.prompt_builder import build_prompt
from app.retriever.simple_retriever import SimpleRetriever


class ChatService:
    def __init__(
        self,
        retriever: SimpleRetriever,
        llm_client: FakeLLMClient,
    ) -> None:
        self.retriever = retriever
        self.llm_client = llm_client

    def ask(self, question: str) -> tuple[str, list[str]]:
        chunks = self.retriever.search(question)

        prompt = build_prompt(
            question=question,
            chunks=chunks,
        )

        answer = self.llm_client.generate(
            prompt=prompt,
            has_context=bool(chunks),
        )

        sources = [
            chunk.title
            for chunk in chunks
        ]

        return answer, sources