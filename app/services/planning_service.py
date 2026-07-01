from app.schemas.planning import PlanningRequest, PlanningResponse


class PlanningService:

    def create_plan(self, request: PlanningRequest):

        return PlanningResponse(
            objective=request.objective,
            phases=[
                "Discovery",
                "Architecture",
                "Development",
                "Validation",
                "Deployment",
            ],
            milestones=[
                "Define requirements",
                "Build MVP",
                "Complete testing",
                "Pilot launch",
                "Production rollout",
            ],
            first_action="Gather all available requirements and constraints.",
        )


planning_service = PlanningService()