from fastapi import APIRouter

from app.schemas.risk import RiskRequest, RiskResponse
from app.services.risk_service import risk_service

router = APIRouter(prefix="/risk", tags=["Risk"])


@router.post("/analyze", response_model=RiskResponse)
def analyze_risk(request: RiskRequest):
    return risk_service.analyze(request)