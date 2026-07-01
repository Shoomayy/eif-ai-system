class Agent:

    def run(self, text: str):

        text = text.lower()

        if "startup" in text or "build" in text:
            tasks = [
                "Research market",
                "Define product",
                "Build MVP",
                "Launch"
            ]
        else:
            tasks = [
                "Understand request",
                "Respond clearly"
            ]

        return {
            "goal": text,
            "tasks": tasks,
            "next_action": "Execute step-by-step"
        }