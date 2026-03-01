from fastapi import APIRouter

router = APIRouter()


@router.get("/health", summary="Health check")
async def health():
    """Verifica se o serviço está rodando."""
    return {"status": "ok"}
