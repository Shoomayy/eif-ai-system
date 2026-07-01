from fastapi import APIRouter

from app.schemas.context import ContextRequest, ContextResponse
from app.services.context_service import context_service

router = APIRouter(prefix="/context", tags=["Context"])


@router.post("/update", response_model=ContextResponse)
def update_context(request: ContextRequest):
    return context_service.update(request)