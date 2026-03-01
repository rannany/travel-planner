from fastapi import APIRouter

from app.db.schemas import ChatMessage, ChatResponse, ChatSessionCreate, ChatSessionResponse
from app.services import agent_service

router = APIRouter(prefix="/chat", tags=["chat"])


@router.post("/sessions", response_model=ChatSessionResponse, status_code=201, summary="Criar sessão de chat")
async def create_chat_session(data: ChatSessionCreate):
    """Cria uma nova sessão para interagir com os agentes de IA."""
    user_id = str(data.user_id) if data.user_id else None
    result = await agent_service.create_session(user_id=user_id)
    return result


@router.post("", response_model=ChatResponse, summary="Enviar mensagem ao agente")
async def send_chat_message(data: ChatMessage):
    """Envia uma mensagem ao pipeline de agentes e retorna o plano de viagem gerado."""
    result = await agent_service.send_message(
        session_id=data.session_id,
        message=data.message,
        user_id=data.user_id,
    )
    return result
