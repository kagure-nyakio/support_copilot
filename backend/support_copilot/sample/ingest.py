import logging

import httpx
from pydantic import ValidationError
from sqlalchemy.exc import SQLAlchemyError
from sqlmodel import Session

from support_copilot.db import engine, init_db
from support_copilot.sample import service as crud
from support_copilot.sample.models import SampleItemCreate

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

TODOS_URL = "https://jsonplaceholder.typicode.com/todos"


def fetch_todos(limit: int = 5) -> list[dict]:
    response = httpx.get(TODOS_URL, params={"_limit": limit}, timeout=10.0)
    response.raise_for_status()
    return response.json()


def ingest_sample_todos() -> None:
    try:
        todos = fetch_todos(limit=5)
    except httpx.HTTPStatusError as exc:
        logger.error(
            "HTTP error %s while fetching todos: %s", exc.response.status_code, exc
        )
        return
    except httpx.RequestError as exc:
        logger.error("Network error while connecting to %s: %s", exc.request.url, exc)
        return

    with Session(engine) as session:
        init_db(session)
        for todo in todos:
            try:
                item_in = SampleItemCreate(
                    source_id=todo["id"],
                    title=todo["title"],
                    body=f"User {todo['userId']} - completed: {todo['completed']}",
                )
                crud.upsert_sample_item(session=session, item_in=item_in)
            except (KeyError, ValidationError) as exc:
                logger.warning("Skipping invalid todo %s: %s", todo.get("id"), exc)
            except SQLAlchemyError as exc:
                session.rollback()
                logger.error("Database error saving todo %s: %s", todo.get("id"), exc)

    logger.info("Finished ingesting %d sample todos.", len(todos))


if __name__ == "__main__":
    ingest_sample_todos()
