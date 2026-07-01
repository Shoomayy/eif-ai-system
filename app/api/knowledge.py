from fastapi import APIRouter

from app.schemas.knowledge import (
    KnowledgeCreateRequest,
    KnowledgeCreateResponse,
    KnowledgeListResponse,
)
from app.services.knowledge_service import knowledge_service

router = APIRouter(prefix="/knowledge", tags=["Knowledge"])


@router.post("/create", response_model=KnowledgeCreateResponse)
def create_knowledge(request: KnowledgeCreateRequest):
    return knowledge_service.create(request)


@router.get("/list", response_model=KnowledgeListResponse)
def list_knowledge():
    return knowledge_service.list()