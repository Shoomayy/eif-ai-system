from fastapi import APIRouter
from app.core.cognitive.cognitive_engine import CognitiveEngine

router = APIRouter()

engine = CognitiveEngine()


@router.post("/process")
def process_brain(payload: dict):
    user_input = payload.get("input")

    return engine.process(user_input)
