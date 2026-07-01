from pydantic import BaseModel


class RiskRequest(BaseModel):
    objective: str


class RiskResponse(BaseModel):
    overall_risk: str
    risks: list[str]
    mitigations: list[str]
    recommendation: str