from fastapi import APIRouter

from app.schemas.organization import (
    OrganizationRequest,
    OrganizationResponse,
)
from app.services.organization_service import OrganizationDesigner


router = APIRouter(prefix="/organization", tags=["Organization"])

designer = OrganizationDesigner()


@router.post("/design", response_model=OrganizationResponse)
def design_organization(request: OrganizationRequest):
    return designer.analyze(request)