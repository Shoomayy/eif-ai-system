from pydantic import BaseModel


class MemorySaveRequest(BaseModel):
    title: str
    content: str
    category: str = "general"


class MemoryRecord(BaseModel):
    id: int
    title: str
    content: str
    category: str


class MemorySaveResponse(BaseModel):
    status: str
    memory: MemoryRecord


class MemoryListResponse(BaseModel):
    memories: list[MemoryRecord]