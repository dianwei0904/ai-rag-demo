import os

from dotenv import load_dotenv


load_dotenv()

api_key = os.getenv("OPENAI_API_KEY")

if api_key:
    print("OPENAI_API_KEY 讀取成功")
    print(f"Key 開頭：{api_key[:7]}...")
else:
    print("OPENAI_API_KEY 讀取失敗")