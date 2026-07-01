from pydantic import BaseModel


class OrchestratorRequest(BaseModel):
    goal: str


class OrchestratorResponse(BaseModel):
    goal: str
    engines_used: list[str]
    constitution_check: str
    principles_check: str
    memory_context: str
    organization_output: str
    execution_output: str
    final_response: str
    next_step: str