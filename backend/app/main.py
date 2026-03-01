import os
from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from loguru import logger

from app.api.router import api_router
from app.logging import setup_logging
from app.middleware import RequestLoggingMiddleware

setup_logging()


@asynccontextmanager
async def lifespan(app: FastAPI):
    if not os.environ.get("TESTING"):
        try:
            from alembic import command
            from alembic.config import Config

            alembic_cfg = Config("alembic/alembic.ini")
            command.upgrade(alembic_cfg, "head")
            logger.info("Database migrations applied successfully")
        except Exception:
            logger.exception("Failed to run database migrations")
    yield


app = FastAPI(
    title="Travel Planner API",
    version="0.1.0",
    description="API para planejamento de viagens com agentes de IA. "
    "Busca voos, hospedagens, cria roteiros e gerencia orçamentos.",
    lifespan=lifespan,
    openapi_tags=[
        {"name": "health", "description": "Status do serviço"},
        {"name": "users", "description": "Cadastro e consulta de usuários"},
        {"name": "trips", "description": "CRUD de viagens planejadas"},
        {"name": "chat", "description": "Interação com os agentes de IA"},
    ],
)

app.add_middleware(RequestLoggingMiddleware)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(api_router)
