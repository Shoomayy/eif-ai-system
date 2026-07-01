from app.schemas.strategy import StrategyRequest, StrategyResponse


class StrategyService:

    def analyze(self, request: StrategyRequest):

        return StrategyResponse(
            goal=request.goal,
            strategic_position="Early-stage opportunity with high upside if validated carefully.",
            best_path="Start with a focused MVP, prove demand, then scale using automation.",
            tradeoffs=[
                "Speed vs quality",
                "Automation vs control",
                "Low cost vs enterprise-grade infrastructure",
            ],
            recommendation="Validate the smallest valuable version before expanding.",
        )


strategy_service = StrategyService()