from app.modules.router.router import Router


class OrchestratorV2:

    def __init__(self):
        self.router = Router()

    def process(self, text: str):

        result = self.router.route(text)

        return {
            "input": text,
            "brain": result.get("brain"),
            "all_thoughts": result.get("all_thoughts"),
            "final_output": result.get("final_output")
        }