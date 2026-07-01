from app.schemas.principles import (
    PrincipleCreateRequest,
    PrincipleCreateResponse,
    PrincipleListResponse,
    PrincipleRecord,
)


class PrinciplesService:
    def __init__(self):
        self.principles: list[PrincipleRecord] = []
        self.next_id = 1

    def create(self, request: PrincipleCreateRequest) -> PrincipleCreateResponse:
        principle = PrincipleRecord(
            id=self.next_id,
            title=request.title,
            statement=request.statement,
            category=request.category,
        )

        self.principles.append(principle)
        self.next_id += 1

        return PrincipleCreateResponse(
            status="saved",
            principle=principle,
        )

    def list_all(self) -> PrincipleListResponse:
        return PrincipleListResponse(
            principles=self.principles,
        )


principles_service = PrinciplesService()