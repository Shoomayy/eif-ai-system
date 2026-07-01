class AgentNode:

    def __init__(self, name: str, bus):

        self.name = name
        self.bus = bus

    def run(self):

        task = self.bus.receive(self.name)

        if not task:
            return None

        # simulate processing
        result = {
            "agent": self.name,
            "task": task,
            "status": "completed",
            "output": f"{self.name} processed {task}"
        }

        return result