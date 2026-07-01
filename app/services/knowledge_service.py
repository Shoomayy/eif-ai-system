from app.schemas.knowledge import (
    KnowledgeCreateRequest,
    KnowledgeCreateResponse,
    KnowledgeListResponse,
    KnowledgeRecord,
)


class KnowledgeService:

    def __init__(self):
        self.knowledge = []
        self.next_id = 1

    def create(self, request: KnowledgeCreateRequest):

        record = KnowledgeRecord(
            id=self.next_id,
            title=request.title,
            content=request.content,
            source=request.source,
        )

        self.knowledge.append(record)
        self.next_id += 1

        return KnowledgeCreateResponse(
            status="saved",
            knowledge=record,
        )

    def list(self):

        return KnowledgeListResponse(
            knowledge=self.knowledge,
        )


knowledge_service = KnowledgeService()