import json
import os


class ViralMemory:

    def __init__(self, file_path="viral_memory.json"):

        self.file_path = file_path

        if not os.path.exists(self.file_path):
            with open(self.file_path, "w") as f:
                json.dump({}, f)

    def load(self):

        with open(self.file_path, "r") as f:
            return json.load(f)

    def save(self, data):

        with open(self.file_path, "w") as f:
            json.dump(data, f, indent=2)

    # 📊 RECORD REAL PERFORMANCE
    def record(self, topic: str, score: float):

        data = self.load()

        if topic not in data:
            data[topic] = []

        data[topic].append(score)

        self.save(data)

    # 📈 PURE LEARNING AVERAGE
    def get_score(self, topic: str):

        data = self.load()

        if topic not in data or len(data[topic]) == 0:
            return 0.5  # neutral baseline

        return sum(data[topic]) / len(data[topic])