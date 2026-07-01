from app.schemas.simulation import SimulationRequest, SimulationResponse


class SimulationService:

    def simulate(self, request: SimulationRequest) -> SimulationResponse:

        return SimulationResponse(
            scenario=request.scenario,
            likely_outcome="Moderate success if executed gate by gate.",
            upside=[
                "Faster validation",
                "Lower wasted cost",
                "Clearer execution path",
            ],
            downside=[
                "Requires consistent testing",
                "May move slower at the beginning",
                "Depends on accurate assumptions",
            ],
            recommendation="Proceed with a small controlled pilot before scaling.",
        )


simulation_service = SimulationService()