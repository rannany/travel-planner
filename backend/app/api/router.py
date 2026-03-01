from fastapi import APIRouter

from app.api.chat import router as chat_router
from app.api.health import router as health_router
from app.api.trips import router as trips_router
from app.api.users import router as users_router

api_router = APIRouter(prefix="/api")
api_router.include_router(health_router, tags=["health"])
api_router.include_router(users_router)
api_router.include_router(trips_router)
api_router.include_router(chat_router)
