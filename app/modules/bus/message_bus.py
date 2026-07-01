import queue


class MessageBus:

    def __init__(self):
        self.queues = {
            "planner": queue.Queue(),
            "builder": queue.Queue(),
            "analyst": queue.Queue()
        }

    # send task to agent
    def send(self, agent: str, message: dict):
        if agent in self.queues:
            self.queues[agent].put(message)

    # receive task
    def receive(self, agent: str):
        if agent in self.queues and not self.queues[agent].empty():
            return self.queues[agent].get()

        return None