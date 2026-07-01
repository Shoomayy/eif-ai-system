from pydantic import BaseModel


class ConstitutionCreateRequest(BaseModel):
    article: str
    description: str


class ConstitutionArticle(BaseModel):
    id: int
    article: str
    description: str


class ConstitutionCreateResponse(BaseModel):
    status: str
    constitution: ConstitutionArticle


class ConstitutionListResponse(BaseModel):
    constitution: list[ConstitutionArticle]