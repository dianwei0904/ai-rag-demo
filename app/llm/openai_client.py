import os

from dotenv import load_dotenv
from openai import OpenAI

from app.llm.base import LLMClient


class OpenAIClient(LLMClient):
    def __init__(self) -> None:
        load_dotenv()

        api_key = os.getenv("OPENAI_API_KEY")

        if not api_key:
            raise ValueError("找不到 OPENAI_API_KEY，請檢查 .env")

        self.client = OpenAI(api_key=api_key)

    def generate(self, prompt: str) -> str:
        response = self.client.responses.create(
            model="gpt-5-mini",
            input=prompt,
        )

        return response.output_text