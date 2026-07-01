import json
import os


class ViralLoop:

    def __init__(self, file="viral_learning.json"):

        self.file = file

        if not os.path.exists(self.file):
            with open(self.file, "w") as f:
                json.dump({}, f)

    # 📊 LOAD DATA
    def load(self):

        with open(self.file, "r") as f:
            return json.load(f)

    # 💾 SAVE DATA
    def save(self, data):

        with open(self.file, "w") as f:
            json.dump(data, f, indent=2)

    # 🧠 RECORD PERFORMANCE
    def record(self, topic, score):

        data = self.load()

        if topic not in data:
            data[topic] = []

        data[topic].append(score)

        self.save(data)

    # 📈 GET LEARNED SCORE
    def get_score(self, topic):

        data = self.load()

        if topic not in data or len(data[topic]) == 0:
            return 0.5

        return sum(data[topic]) / len(data[topic])

    # 🔥 BOOST VIRALITY
    def boost(self, topic, base_score):

        learned = self.get_score(topic)

        return min(0.99, (base_score * 0.4) + (learned * 0.6))