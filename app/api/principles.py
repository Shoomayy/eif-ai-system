from fastapi import APIRouter

from app.schemas.principles import (
    PrincipleCreateRequest,
    PrincipleCreateResponse,
    PrincipleListResponse,
)
from app.services.principles_service import principles_service

router = APIRouter(prefix="/principles", tags=["Principles"])


@router.post("/create", response_model=PrincipleCreateResponse)
def create_principle(request: PrincipleCreateRequest):
    return principles_service.create(request)


@router.get("/list", response_model=PrincipleListResponse)
def list_principles():
    return principles_service.list_all()