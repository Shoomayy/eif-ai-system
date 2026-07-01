from fastapi import APIRouter

from app.schemas.constitution import (
    ConstitutionCreateRequest,
    ConstitutionCreateResponse,
    ConstitutionListResponse,
)
from app.services.constitution_service import constitution_service

router = APIRouter(prefix="/constitution", tags=["Constitution"])


@router.post("/create", response_model=ConstitutionCreateResponse)
def create_constitution_article(request: ConstitutionCreateRequest):
    return constitution_service.create(request)


@router.get("/list", response_model=ConstitutionListResponse)
def list_constitution():
    return constitution_service.list_all()