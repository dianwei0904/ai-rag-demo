from app.llm.base import LLMClient


class OpenAIClient(LLMClient):
    def generate(self, prompt: str) -> str:
        raise NotImplementedError(
            "OpenAI API integration is not implemented yet."
        )