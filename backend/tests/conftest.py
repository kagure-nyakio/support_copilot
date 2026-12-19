from collections.abc import Generator

import pytest
from fastapi.testclient import TestClient
from sqlmodel import Session

from support_copilot.db import engine, init_db
from support_copilot_web.main import app


@pytest.fixture(scope="session", autouse=True)
def setup_db() -> None:
    with Session(engine) as session:
        init_db(session)


@pytest.fixture
def session() -> Generator[Session, None, None]:
    with Session(engine) as session:
        yield session


@pytest.fixture
def client() -> TestClient:
    return TestClient(app)
