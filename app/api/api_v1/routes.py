from fastapi import APIRouter

from app.api.api_v1.health import router as health_router

from app.api.api_v1.ask import router as ask_router
from app.api.api_v1.user_account import router as user_account_router

api_router = APIRouter()

api_router.include_router(
    health_router, 
    prefix="/health", 
    tags=["health"]
)
