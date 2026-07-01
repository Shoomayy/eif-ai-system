from app.youtube_system.learning.learning_loop import LearningLoop


class MoneyEngine:

    def __init__(self):

        self.memory = LearningLoop()

    def process(self, request: str):

        topic = self.extract_topic(request)

        intelligence = self.memory.get_intelligence(topic)

        return {
            "input": request,

            "idea": f"AI business based on {topic}",

            "money_models": self.money_models(topic),

            "execution": self.execution_plan(),

            # 🧠 LEARNING BOOST
            "profit_score": round(intelligence, 2)
        }

    def extract_topic(self, text):

        text = text.lower()

        if "gym" in text:
            return "fitness"

        if "ai" in text:
            return "ai"

        if "money" in text:
            return "finance"

        return "general"

    def money_models(self, topic):

        return [
            "Freelancing",
            "Digital Product",
            "SaaS Tool",
            "Agency Model"
        ]

    def execution_plan(self):

        return [
            "Test idea fast",
            "Get first user",
            "Improve manually",
            "Automate later"
        ]