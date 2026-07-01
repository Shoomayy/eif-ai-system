from pydantic import BaseModel


class ContextRequest(BaseModel):
    message: str


class ContextResponse(BaseModel):
    current_context: str
    extracted_topic: str
    stored: bool