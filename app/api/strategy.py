from fastapi import APIRouter

from app.schemas.strategy import StrategyRequest, StrategyResponse
from app.services.strategy_service import strategy_service

router = APIRouter(prefix="/strategy", tags=["Strategy"])


@router.post("/analyze", response_model=StrategyResponse)
def analyze_strategy(request: StrategyRequest):
    return strategy_service.analyze(request)