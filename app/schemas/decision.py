from pydantic import BaseModel


class DecisionRequest(BaseModel):
    problem: str


class DecisionResponse(BaseModel):
    recommended_option: str
    reasoning: str
    risks: list[str]
    confidence: str
    next_step: str