import json
import os


class LearningLoop:

    def __init__(self, file="learning_memory.json"):

        self.file = file

        if not os.path.exists(self.file):
            with open(self.file, "w") as f:
                json.dump({}, f)

    # 💾 SAVE RESULTS
    def save_result(self, topic, viral_score, money_score):

        data = self.load()

        if topic not in data:
            data[topic] = {
                "viral": [],
                "money": []
            }

        data[topic]["viral"].append(viral_score)
        data[topic]["money"].append(money_score)

        self.save(data)

    # 📊 LOAD MEMORY
    def load(self):

        with open(self.file, "r") as f:
            return json.load(f)

    def save(self, data):

        with open(self.file, "w") as f:
            json.dump(data, f, indent=2)

    # 🧠 GET SMART SCORE (LEARNED INTELLIGENCE)
    def get_intelligence(self, topic):

        data = self.load()

        if topic not in data:
            return 0.5

        viral_avg = sum(data[topic]["viral"]) / len(data[topic]["viral"]) if data[topic]["viral"] else 0.5
        money_avg = sum(data[topic]["money"]) / len(data[topic]["money"]) if data[topic]["money"] else 0.5

        return (viral_avg * 0.5) + (money_avg * 0.5)