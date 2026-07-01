from app.services.engines.organization import OrganizationEngine
from app.services.engines.execution import ExecutionEngine
from app.services.engines.general import GeneralEngine


class IntelligenceRouter:

    def route(self, request):

        # ✅ FIX: extract string safely
        if hasattr(request, "request"):
            text = request.request.lower()
        else:
            text = str(request).lower()

        # ORGANIZATION
        if any(word in text for word in ["organization", "company", "structure", "team"]):
            return OrganizationEngine().run(request.request if hasattr(request, "request") else request)

        # EXECUTION
        if any(word in text for word in ["build", "plan", "startup", "roadmap", "execute"]):
            return ExecutionEngine().run(request.request if hasattr(request, "request") else request)

        # DEFAULT
        return GeneralEngine().run(request.request if hasattr(request, "request") else request)