from pydantic import BaseModel


class ExecutionRequest(BaseModel):
    objective: str


class ExecutionTask(BaseModel):
    title: str
    priority: str
    owner: str
    expected_output: str


class ExecutionResponse(BaseModel):
    project_name: str
    phases: list[str]
    tasks: list[ExecutionTask]
    next_step: str