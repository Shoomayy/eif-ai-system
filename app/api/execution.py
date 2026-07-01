from fastapi import APIRouter

from app.schemas.execution import (
    ExecutionRequest,
    ExecutionResponse,
)
from app.services.execution_service import ExecutionEngine

router = APIRouter(prefix="/execution", tags=["Execution"])

engine = ExecutionEngine()


@router.post("/plan", response_model=ExecutionResponse)
def create_execution_plan(request: ExecutionRequest):
    return engine.plan(request)