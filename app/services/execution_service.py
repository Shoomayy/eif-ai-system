from app.core.openai_client import ask_ai
from app.schemas.execution import (
    ExecutionRequest,
    ExecutionResponse,
    ExecutionTask,
)


class ExecutionEngine:

    def plan(
        self,
        request: ExecutionRequest,
    ) -> ExecutionResponse:

        prompt = f"""
You are the Chief Operating Officer of the Enterprise Intelligence Framework.

Create an execution plan for:

{request.objective}

Return:

Project Name
Phases
Top priorities

Keep it concise.
"""

        ai_response = ask_ai(prompt)

        return ExecutionResponse(
            project_name=request.objective,
            phases=[
                "Planning",
                "Foundation",
                "Execution",
                "Review",
            ],
            tasks=[
                ExecutionTask(
                    title="Review AI execution plan",
                    priority="High",
                    owner="Founder",
                    expected_output=ai_response,
                )
            ],
            next_step="Approve execution plan",
        )