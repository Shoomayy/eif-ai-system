from pydantic import BaseModel


class LearningRequest(BaseModel):
    lesson: str
    outcome: str


class LearningRecord(BaseModel):
    id: int
    lesson: str
    outcome: str


class LearningResponse(BaseModel):
    status: str
    learning: LearningRecord


class LearningListResponse(BaseModel):
    learning: list[LearningRecord]