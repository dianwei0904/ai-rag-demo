from sentence_transformers import SentenceTransformer


MODEL_NAME = (
    "sentence-transformers/"
    "paraphrase-multilingual-MiniLM-L12-v2"
)


def main() -> None:
    model = SentenceTransformer(MODEL_NAME)

    question = "如何建立磁碟陣列？"

    chunks = [
        "建立 RAID 時，先開啟 Storage Manager，選擇硬碟與 RAID 類型。",
        "若要啟用 FTP，請進入控制台並開啟 FTP 功能。",
        "帳號無法登入時，請先確認帳號與密碼是否正確。",
    ]

    texts = [
        question,
        *chunks,
    ]

    embeddings = model.encode(
        texts,
        normalize_embeddings=True,
    )

    question_embedding = embeddings[0]
    chunk_embeddings = embeddings[1:]

    similarities = chunk_embeddings @ question_embedding

    results = sorted(
        zip(chunks, similarities, strict=True),
        key=lambda item: float(item[1]),
        reverse=True,
    )

    print(f"問題：{question}")
    print(f"向量維度：{len(question_embedding)}")
    print()

    for index, (chunk, score) in enumerate(results, start=1):
        print(f"排名 {index}")
        print(f"相似度：{float(score):.4f}")
        print(f"內容：{chunk}")
        print("-" * 50)


if __name__ == "__main__":
    main()