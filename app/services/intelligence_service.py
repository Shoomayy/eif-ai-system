from app.modules.orchestrator_v3.orchestrator import OrchestratorV3


class IntelligenceService:

    def __init__(self):
        self.orchestrator = OrchestratorV3()

    def process(self, request: str):

        if hasattr(request, "request"):
            request = request.request

        return self.orchestrator.process(request)