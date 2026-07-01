from fastapi import APIRouter

from app.schemas.learning import (
    LearningRequest,
    LearningResponse,
    LearningListResponse,
)
from app.services.learning_service import learning_service

router = APIRouter(prefix="/learning", tags=["Learning"])


@router.post("/learn", response_model=LearningResponse)
def learn(request: LearningRequest):
    return learning_service.learn(request)


@router.get("/list", response_model=LearningListResponse)
def list_learning():
    return learning_service.list()