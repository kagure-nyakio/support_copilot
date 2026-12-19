from contextlib import asynccontextmanager

from fastapi import FastAPI
from sqlmodel import Session

from app.api.main import api_router
from app.core.db import engine, init_db


@asynccontextmanager
async def lifespan(app: FastAPI):
    with Session(engine) as session:
        init_db(session)
    yield


app = FastAPI(title="Support Copilot API", lifespan=lifespan)
app.include_router(api_router, prefix="/api/v1")
