import json
import os

class EnterpriseMemory:

    def __init__(self, file_path="enterprise_memory.json"):
        self.file_path = file_path

        if not os.path.exists(self.file_path):
            with open(self.file_path, "w") as f:
                json.dump({"goals": [], "tasks": [], "agents": {}}, f)

    def load(self):
        with open(self.file_path, "r") as f:
            return json.load(f)

    def save(self, data):
        with open(self.file_path, "w") as f:
            json.dump(data, f, indent=2)

    def add_goal(self, goal):
        data = self.load()
        data["goals"].append(goal)
        self.save(data)
        return goal

    def add_task(self, task):
        data = self.load()
        data["tasks"].append(task)
        self.save(data)
        return task

    def update_agent(self, name, state):
        data = self.load()
        data["agents"][name] = state
        self.save(data)
        return state