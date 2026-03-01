import uuid

from fastapi import APIRouter, HTTPException, Query

from app.api.deps import DBSession
from app.db import crud
from app.db.schemas import TripCreate, TripRead, TripSummary, TripUpdate

router = APIRouter(prefix="/trips", tags=["trips"])


@router.post("", response_model=TripRead, status_code=201, summary="Criar viagem")
async def create_trip(data: TripCreate, session: DBSession):
    """Salva um plano de viagem com itinerário e custos."""
    user = await crud.get_user(session, data.user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    trip = await crud.create_trip(session, data)
    return trip


@router.get("", response_model=list[TripSummary], summary="Listar viagens")
async def list_trips(session: DBSession, user_id: uuid.UUID = Query(..., description="ID do usuário")):
    """Lista todas as viagens de um usuário, ordenadas por data de criação."""
    trips = await crud.list_trips(session, user_id)
    return trips


@router.get("/{trip_id}", response_model=TripRead, summary="Detalhes da viagem")
async def get_trip(trip_id: uuid.UUID, session: DBSession):
    """Retorna os detalhes completos de uma viagem, incluindo itinerário e custos."""
    trip = await crud.get_trip(session, trip_id)
    if not trip:
        raise HTTPException(status_code=404, detail="Trip not found")
    return trip


@router.put("/{trip_id}", response_model=TripRead, summary="Atualizar viagem")
async def update_trip(trip_id: uuid.UUID, data: TripUpdate, session: DBSession):
    """Atualiza campos de uma viagem existente."""
    trip = await crud.update_trip(session, trip_id, data)
    if not trip:
        raise HTTPException(status_code=404, detail="Trip not found")
    return trip


@router.delete("/{trip_id}", status_code=204, summary="Deletar viagem")
async def delete_trip(trip_id: uuid.UUID, session: DBSession):
    """Remove uma viagem e todos os dados associados."""
    deleted = await crud.delete_trip(session, trip_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Trip not found")
