from pydantic import BaseModel


class SessionRequest(BaseModel):
    session_id: str
    message: str


class SessionResponse(BaseModel):
    session_id: str
    messages: list[str]
    status: str