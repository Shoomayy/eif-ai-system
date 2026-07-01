from fastapi import APIRouter

from app.schemas.planning import PlanningRequest, PlanningResponse
from app.services.planning_service import planning_service

router = APIRouter(prefix="/planning", tags=["Planning"])


@router.post("/generate", response_model=PlanningResponse)
def generate_plan(request: PlanningRequest):
    return planning_service.create_plan(request)