from app.schemas.memory import (
    MemoryRecord,
    MemorySaveRequest,
    MemorySaveResponse,
    MemoryListResponse,
)


class MemoryService:
    def __init__(self):
        self.memories: list[MemoryRecord] = []
        self.next_id = 1

    def save(self, request: MemorySaveRequest) -> MemorySaveResponse:
        memory = MemoryRecord(
            id=self.next_id,
            title=request.title,
            content=request.content,
            category=request.category,
        )

        self.memories.append(memory)
        self.next_id += 1

        return MemorySaveResponse(
            status="saved",
            memory=memory,
        )

    def list_all(self) -> MemoryListResponse:
        return MemoryListResponse(
            memories=self.memories,
        )


memory_service = MemoryService()