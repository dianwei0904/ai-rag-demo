from app.retriever.simple_retriever import DocumentChunk


SYSTEM_PROMPT = """
你是一位 NAS 技術客服。

請遵守以下規則：

1. 只能根據提供的知識庫內容回答。
2. 不得自行猜測或補充知識庫未提供的內容。
3. 回答必須使用繁體中文。
4. 若知識庫沒有相關資料，請回答：
   「目前知識庫沒有相關資訊。」
5. 回答內容應清楚、簡潔並使用條列方式。
""".strip()


def build_prompt(
    question: str,
    chunks: list[DocumentChunk],
) -> str:
    if chunks:
        context = "\n\n".join(
            f"【{chunk.title}】\n{chunk.content}"
            for chunk in chunks
        )
    else:
        context = "目前沒有檢索到任何相關知識庫內容。"

    return f"""
【System Prompt】

{SYSTEM_PROMPT}

【Knowledge Context】

{context}

【User Question】

{question}
""".strip()