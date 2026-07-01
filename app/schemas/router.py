from pydantic import BaseModel


class RouterRequest(BaseModel):
    request: str


class RouterResponse(BaseModel):
    request: str
    selected_engines: list[str]
    reason: str