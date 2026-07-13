from app.retriever.simple_retriever import SimpleRetriever


def test_retriever_finds_raid_chunks() -> None:
    retriever = SimpleRetriever()

    results = retriever.search("如何建立磁碟陣列？")

    titles = {
        chunk.title
        for chunk in results
    }

    assert "RAID 建立流程" in titles
    assert "RAID 注意事項" in titles


def test_retriever_finds_ftp_chunk() -> None:
    retriever = SimpleRetriever()

    results = retriever.search("如何開啟 FTP？")

    titles = {
        chunk.title
        for chunk in results
    }

    assert "FTP 設定方式" in titles


def test_retriever_returns_empty_for_unrelated_question() -> None:
    retriever = SimpleRetriever()

    results = retriever.search("公司 CEO 幾歲？")

    assert results == []


def test_retriever_respects_top_k() -> None:
    retriever = SimpleRetriever(
        top_k=1,
        minimum_score=0.0,
    )

    results = retriever.search("如何建立 RAID？")

    assert len(results) == 1