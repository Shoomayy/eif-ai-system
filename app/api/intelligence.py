from fastapi import APIRouter
from app.services.intelligence_service import IntelligenceService

router = APIRouter()
service = IntelligenceService()


@router.post("/query")
def query(request: dict):

    user_input = request.get("request")

    if not user_input:
        return {"error": "no request provided"}

    return service.process(user_input)