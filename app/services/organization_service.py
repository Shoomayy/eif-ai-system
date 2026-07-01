from app.core.openai_client import ask_ai
from app.schemas.organization import (
    OrganizationRequest,
    OrganizationResponse,
)


class OrganizationDesigner:

    def analyze(
        self,
        request: OrganizationRequest,
    ) -> OrganizationResponse:

        prompt = f"""
You are the Organization Designer inside the Enterprise Intelligence Framework.

Design the first simple organization blueprint for this company idea:

{request.idea}

Return:
1. A clear mission
2. Four core departments
3. The next step to build the company

Keep it concise.
"""

        ai_response = ask_ai(prompt)

        return OrganizationResponse(
            mission=ai_response,
            departments=[
                "Executive",
                "Operations",
                "AI Resources",
                "Execution",
            ],
            next_step="Review the AI-generated organization blueprint",
        )