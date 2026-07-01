from pydantic import BaseModel


class OrganizationRequest(BaseModel):
    idea: str


class OrganizationResponse(BaseModel):
    mission: str
    departments: list[str]
    next_step: str