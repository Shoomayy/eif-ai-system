from pydantic import BaseModel


class WorkflowRequest(BaseModel):
    goal: str


class WorkflowResponse(BaseModel):
    goal: str
    engines_used: list[str]
    strategy: str
    plan: str
    simulation: str
    risk: str
    decision: str
    final_recommendation: str