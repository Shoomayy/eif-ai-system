from fastapi import APIRouter

from app.schemas.decision import (
    DecisionRequest,
    DecisionResponse,
)
from app.services.decision_service import decision_service

router = APIRouter(prefix="/decision", tags=["Decision"])


@router.post("/analyze", response_model=DecisionResponse)
def analyze_decision(request: DecisionRequest):
    return decision_service.analyze(request)