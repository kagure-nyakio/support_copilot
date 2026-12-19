from sqlalchemy import text
from sqlmodel import Session, SQLModel, create_engine

from app import models
from app.core.config import settings

engine = create_engine(
    str(settings.SQLALCHEMY_DATABASE_URI),
    pool_pre_ping=True,
    pool_size=5,
    max_overflow=10,
    pool_recycle=1800,
)


def init_db(session: Session) -> None:
    session.exec(text("CREATE EXTENSION IF NOT EXISTS vector"))
    session.commit()
    SQLModel.metadata.create_all(engine)
