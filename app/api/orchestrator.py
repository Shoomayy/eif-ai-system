from fastapi import APIRouter

from app.schemas.orchestrator import (
    OrchestratorRequest,
    OrchestratorResponse,
)
from app.services.orchestrator_service import orchestrator_service

router = APIRouter(prefix="/orchestrator", tags=["Orchestrator"])


@router.post("/run", response_model=OrchestratorResponse)
def run_orchestrator(request: OrchestratorRequest):
    return orchestrator_service.run(request)