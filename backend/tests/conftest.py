from collections.abc import Generator

import pytest
from app.main import app
from fastapi.testclient import TestClient
from sqlmodel import Session

from app.core.db import engine, init_db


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
