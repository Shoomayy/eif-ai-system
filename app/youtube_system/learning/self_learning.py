import json
import os


class SelfLearning:

    def __init__(self, file="learning_memory.json"):

        self.file = file

        if not os.path.exists(self.file):
            with open(self.file, "w") as f:
                json.dump({}, f)

    # 💾 LOAD DATA
    def load(self):

        with open(self.file, "r") as f:
            return json.load(f)

    # 💾 SAVE DATA
    def save(self, data):

        with open(self.file, "w") as f:
            json.dump(data, f, indent=2)

    # 📊 STORE PERFORMANCE DATA
    def store(self, topic, viral_score, money_score):

        data = self.load()

        if topic not in data:
            data[topic] = {
                "viral": [],
                "money": []
            }

        data[topic]["viral"].append(viral_score)
        data[topic]["money"].append(money_score)

        self.save(data)

    # 🧠 GET LEARNED INTELLIGENCE
    def get_intelligence(self, topic):

        data = self.load()

        if topic not in data:
            return 0.5

        viral = data[topic]["viral"]
        money = data[topic]["money"]

        viral_avg = sum(viral) / len(viral) if viral else 0.5
        money_avg = sum(money) / len(money) if money else 0.5

        # 🔥 COMBINED INTELLIGENCE SCORE
        return (viral_avg * 0.5) + (money_avg * 0.5)