from contextlib import asynccontextmanager

from fastapi import FastAPI
from sqlmodel import Session

from support_copilot.db import engine, init_db
from support_copilot_web.routers.api import api_router


@asynccontextmanager
async def lifespan(app: FastAPI):
    with Session(engine) as session:
        init_db(session)
    yield


app = FastAPI(title="Support Copilot API", lifespan=lifespan)
app.include_router(api_router, prefix="/api/v1")
