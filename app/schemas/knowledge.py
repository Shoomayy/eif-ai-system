from pydantic import BaseModel


class KnowledgeCreateRequest(BaseModel):
    title: str
    content: str
    source: str = "manual"


class KnowledgeRecord(BaseModel):
    id: int
    title: str
    content: str
    source: str


class KnowledgeCreateResponse(BaseModel):
    status: str
    knowledge: KnowledgeRecord


class KnowledgeListResponse(BaseModel):
    knowledge: list[KnowledgeRecord]