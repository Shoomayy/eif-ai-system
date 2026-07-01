from fastapi import APIRouter

from app.schemas.session import SessionRequest, SessionResponse
from app.services.session_service import session_service

router = APIRouter(prefix="/session", tags=["Session"])


@router.post("/update", response_model=SessionResponse)
def update_session(request: SessionRequest):
    return session_service.update(request)