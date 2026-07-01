from fastapi import APIRouter

from app.schemas.memory import (
    MemorySaveRequest,
    MemorySaveResponse,
    MemoryListResponse,
)
from app.services.memory_service import memory_service

router = APIRouter(prefix="/memory", tags=["Memory"])


@router.post("/save", response_model=MemorySaveResponse)
def save_memory(request: MemorySaveRequest):
    return memory_service.save(request)


@router.get("/list", response_model=MemoryListResponse)
def list_memories():
    return memory_service.list_all()