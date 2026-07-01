import json
import os


class TaskStore:

    def __init__(self, file="tasks.json"):
        self.file = file

        if not os.path.exists(self.file):
            with open(self.file, "w") as f:
                json.dump([], f)

    def add_task(self, task):

        data = self.get_all()
        data.append(task)

        with open(self.file, "w") as f:
            json.dump(data, f, indent=2)

    def get_all(self):

        with open(self.file, "r") as f:
            return json.load(f)