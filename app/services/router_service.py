from app.schemas.router import RouterRequest, RouterResponse


class RouterService:

    def route(self, request: RouterRequest):

        text = request.request.lower()

        engines = []

        if "strategy" in text or "business" in text or "launch" in text:
            engines.append("Strategy Engine")

        if "plan" in text or "roadmap" in text:
            engines.append("Planning Engine")

        if "risk" in text:
            engines.append("Risk Engine")

        if "decision" in text:
            engines.append("Decision Engine")

        if "simulate" in text:
            engines.append("Simulation Engine")

        if "remember" in text or "memory" in text:
            engines.append("Memory Engine")

        if "learn" in text:
            engines.append("Learning Engine")

        if "knowledge" in text:
            engines.append("Knowledge Engine")

        if "organization" in text:
            engines.append("Organization Engine")

        if "execute" in text:
            engines.append("Execution Engine")

        if not engines:
            engines = [
                "Strategy Engine",
                "Planning Engine",
                "Decision Engine",
            ]

        return RouterResponse(
            request=request.request,
            selected_engines=engines,
            reason="EIF selected engines based on the user's objective.",
        )


router_service = RouterService()