from pydantic import BaseModel


class ChatRequest(BaseModel):
    message: str


class ChatResponse(BaseModel):
    user_message: str
    engines_used: list[str]
    response: str