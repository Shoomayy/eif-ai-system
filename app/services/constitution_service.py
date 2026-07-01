from app.schemas.constitution import (
    ConstitutionArticle,
    ConstitutionCreateRequest,
    ConstitutionCreateResponse,
    ConstitutionListResponse,
)


class ConstitutionService:
    def __init__(self):
        self.constitution: list[ConstitutionArticle] = []
        self.next_id = 1

    def create(
        self,
        request: ConstitutionCreateRequest,
    ) -> ConstitutionCreateResponse:

        article = ConstitutionArticle(
            id=self.next_id,
            article=request.article,
            description=request.description,
        )

        self.constitution.append(article)
        self.next_id += 1

        return ConstitutionCreateResponse(
            status="saved",
            constitution=article,
        )

    def list_all(self) -> ConstitutionListResponse:
        return ConstitutionListResponse(
            constitution=self.constitution,
        )


constitution_service = ConstitutionService()