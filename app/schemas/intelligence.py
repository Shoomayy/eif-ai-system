from pydantic import BaseModel
from typing import Dict, Any


class IntelligenceRequest(BaseModel):
    request: str


class IntelligenceResponse(BaseModel):
    response: Dict[str, Any]
    engine: str
    confidence: float