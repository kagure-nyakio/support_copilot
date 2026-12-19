from fastapi import APIRouter

from support_copilot_web.routers import utils

api_router = APIRouter()
api_router.include_router(utils.router)
