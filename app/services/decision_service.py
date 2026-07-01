from app.schemas.decision import (
    DecisionRequest,
    DecisionResponse,
)


class DecisionService:

    def analyze(self, request: DecisionRequest) -> DecisionResponse:

        problem = request.problem

        return DecisionResponse(
            recommended_option="Option A",
            reasoning=(
                f"EIF analyzed the decision '{problem}' and recommends "
                "Option A because it offers the strongest balance of value, "
                "risk reduction, and long-term sustainability."
            ),
            risks=[
                "Execution risk",
                "Market uncertainty",
                "Resource allocation",
            ],
            confidence="High",
            next_step="Validate assumptions before execution.",
        )


decision_service = DecisionService()