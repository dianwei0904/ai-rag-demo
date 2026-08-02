from app.llm.openai_client import OpenAIClient


llm = OpenAIClient()

answer = llm.generate(
    "請用一句簡單的繁體中文解釋 RAID 是什麼。"
)

print(answer)