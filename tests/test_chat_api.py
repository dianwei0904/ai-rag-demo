from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


def test_health_check_returns_ok() -> None:
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {
        "status": "ok",
    }


def test_chat_returns_raid_answer_and_sources() -> None:
    response = client.post(
        "/chat",
        json={
            "question": "如何建立 RAID？",
        },
    )

    response_body = response.json()

    assert response.status_code == 200
    assert "建立 RAID 的方式如下" in response_body["answer"]
    assert set(response_body["sources"]) == {
        "RAID 建立流程",
        "RAID 注意事項",
    }


def test_chat_returns_fallback_when_no_context_found() -> None:
    response = client.post(
        "/chat",
        json={
            "question": "公司 CEO 幾歲？",
        },
    )

    assert response.status_code == 200
    assert response.json() == {
        "answer": "目前知識庫沒有相關資訊。",
        "sources": [],
    }


def test_chat_rejects_empty_question() -> None:
    response = client.post(
        "/chat",
        json={
            "question": "",
        },
    )

    assert response.status_code == 422