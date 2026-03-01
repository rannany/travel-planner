import uuid

from fastapi import APIRouter, HTTPException

from app.api.deps import DBSession
from app.db import crud
from app.db.schemas import UserCreate, UserRead

router = APIRouter(prefix="/users", tags=["users"])


@router.post("", response_model=UserRead, status_code=201, summary="Criar usuário")
async def create_user(data: UserCreate, session: DBSession):
    """Cria um novo usuário. Retorna 409 se o email já estiver cadastrado."""
    existing = await crud.get_user_by_email(session, data.email)
    if existing:
        raise HTTPException(status_code=409, detail="Email already registered")
    user = await crud.create_user(session, data)
    return user


@router.get("/{user_id}", response_model=UserRead, summary="Obter usuário")
async def get_user(user_id: uuid.UUID, session: DBSession):
    """Retorna os dados de um usuário pelo ID."""
    user = await crud.get_user(session, user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user
