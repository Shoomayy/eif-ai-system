from pydantic import BaseModel


class CommandRequest(BaseModel):
    command: str


class CommandResponse(BaseModel):
    command: str
    selected_engines: list[str]
    workflow: str
    result: str