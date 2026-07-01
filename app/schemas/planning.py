from pydantic import BaseModel


class PlanningRequest(BaseModel):
    objective: str


class PlanningResponse(BaseModel):
    objective: str
    phases: list[str]
    milestones: list[str]
    first_action: str