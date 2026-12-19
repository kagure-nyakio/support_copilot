import pytest
from fastapi.testclient import TestClient
from sqlalchemy import text
from sqlmodel import Session, select

from support_copilot.sample import ingest as ingest_sample
from support_copilot.sample.models import SampleItem


def test_pgvector_extension_enabled(session: Session) -> None:
    result = session.execute(
        text("SELECT extname FROM pg_extension WHERE extname = 'vector'")
    ).first()
    assert result == ("vector",)


def test_health_check_endpoint(client: TestClient) -> None:
    response = client.get("/api/v1/utils/health-check/")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_ingest_is_idempotent(
    session: Session, monkeypatch: pytest.MonkeyPatch
) -> None:
    mock_todos = [
        {"userId": 1, "id": i, "title": f"Todo {i}", "completed": False}
        for i in range(1, 6)
    ]
    monkeypatch.setattr(ingest_sample, "fetch_todos", lambda limit=5: mock_todos)

    ingest_sample.ingest_sample_todos()
    ingest_sample.ingest_sample_todos()

    rows = session.exec(select(SampleItem)).all()
    assert len(rows) == 5
