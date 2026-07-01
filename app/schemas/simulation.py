from pydantic import BaseModel


class SimulationRequest(BaseModel):
    scenario: str


class SimulationResponse(BaseModel):
    scenario: str
    likely_outcome: str
    upside: list[str]
    downside: list[str]
    recommendation: str