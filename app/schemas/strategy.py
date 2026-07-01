from pydantic import BaseModel


class StrategyRequest(BaseModel):
    goal: str


class StrategyResponse(BaseModel):
    goal: str
    strategic_position: str
    best_path: str
    tradeoffs: list[str]
    recommendation: str