from app.schemas.risk import RiskRequest, RiskResponse


class RiskService:

    def analyze(self, request: RiskRequest) -> RiskResponse:

        return RiskResponse(
            overall_risk="Medium",
            risks=[
                "Execution delay",
                "Cost overrun",
                "Technical complexity",
                "Dependency on external tools",
            ],
            mitigations=[
                "Build in small gates",
                "Commit after every working milestone",
                "Keep dependencies replaceable",
                "Test before scaling",
            ],
            recommendation="Proceed, but validate each gate before expanding.",
        )


risk_service = RiskService()