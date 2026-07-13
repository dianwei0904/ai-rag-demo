from dataclasses import dataclass
from functools import lru_cache

from numpy.typing import NDArray
from sentence_transformers import SentenceTransformer


MODEL_NAME = (
    "sentence-transformers/"
    "paraphrase-multilingual-MiniLM-L12-v2"
)


@dataclass(frozen=True)
class DocumentChunk:
    title: str
    content: str


DEFAULT_CHUNKS = (
    DocumentChunk(
        title="RAID 建立流程",
        content=(
            "RAID 也稱為磁碟陣列。"
            "建立 RAID 時，先開啟 Storage Manager，"
            "選擇 Create RAID，接著選擇硬碟與 RAID 類型，"
            "確認設定後開始建立。"
        ),
    ),
    DocumentChunk(
        title="RAID 注意事項",
        content=(
            "建立 RAID 或磁碟陣列前應先備份重要資料。"
            "部分 RAID 建立流程可能會清除硬碟內原有資料。"
        ),
    ),
    DocumentChunk(
        title="FTP 設定方式",
        content=(
            "若要啟用 FTP，請進入控制台，"
            "選擇檔案服務並開啟 FTP 功能。"
        ),
    ),
)


@lru_cache(maxsize=1)
def load_embedding_model() -> SentenceTransformer:
    return SentenceTransformer(MODEL_NAME)


@lru_cache(maxsize=1)
def load_chunk_embeddings() -> NDArray:
    model = load_embedding_model()

    embedding_texts = [
        build_embedding_text(chunk)
        for chunk in DEFAULT_CHUNKS
    ]

    return model.encode(
        embedding_texts,
        normalize_embeddings=True,
        convert_to_numpy=True,
    )


def build_embedding_text(chunk: DocumentChunk) -> str:
    return f"{chunk.title}\n{chunk.content}"


class SimpleRetriever:
    def __init__(
        self,
        top_k: int = 2,
        minimum_score: float = 0.20,
    ) -> None:
        self.top_k = top_k
        self.minimum_score = minimum_score

        self.model = load_embedding_model()
        self.chunks = DEFAULT_CHUNKS
        self.chunk_embeddings = load_chunk_embeddings()

    def search(self, question: str) -> list[DocumentChunk]:
        question_embedding = self.model.encode(
            question,
            normalize_embeddings=True,
            convert_to_numpy=True,
        )

        similarities = (
            self.chunk_embeddings
            @ question_embedding
        )

        ranked_results = sorted(
            zip(
                self.chunks,
                similarities,
                strict=True,
            ),
            key=lambda item: float(item[1]),
            reverse=True,
        )

        matched_chunks = [
            chunk
            for chunk, score in ranked_results
            if float(score) >= self.minimum_score
        ]

        return matched_chunks[: self.top_k]