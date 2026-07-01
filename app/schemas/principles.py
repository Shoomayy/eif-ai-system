from pydantic import BaseModel


class PrincipleCreateRequest(BaseModel):
    title: str
    statement: str
    category: str = "general"


class PrincipleRecord(BaseModel):
    id: int
    title: str
    statement: str
    category: str


class PrincipleCreateResponse(BaseModel):
    status: str
    principle: PrincipleRecord


class PrincipleListResponse(BaseModel):
    principles: list[PrincipleRecord]