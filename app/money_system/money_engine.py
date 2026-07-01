class MoneyEngine:

    # 💰 MAIN ENTRY
    def process(self, request: str):

        if not request:
            return {"error": "empty_request"}

        topic = self.extract_topic(request)

        return {
            "input": request,

            # 💰 BUSINESS IDEA GENERATION
            "idea": self.generate_idea(topic),

            # 💸 MONEY MODELS
            "money_models": self.money_models(topic),

            # 🚀 EXECUTION PLAN
            "execution": self.execution_plan(topic),

            # 📊 PRIORITY SCORE
            "profit_score": self.profit_score(topic)
        }

    # 🧠 SIMPLE TOPIC DETECTION
    def extract_topic(self, text):

        text = text.lower()

        if "gym" in text:
            return "fitness"

        if "ai" in text:
            return "ai_tools"

        if "marketing" in text:
            return "marketing"

        return "general"

    # 💡 IDEA GENERATOR
    def generate_idea(self, topic):

        return f"Business idea based on {topic} (AI-generated opportunity)"

    # 💰 MONEY MODELS
    def money_models(self, topic):

        base = [
            "Freelancing service",
            "Digital product",
            "SaaS tool",
            "Content monetization",
            "Agency model"
        ]

        if topic == "ai_tools":
            base.append("AI automation service")

        return base

    # 🚀 EXECUTION PLAN
    def execution_plan(self, topic):

        return [
            "Validate idea in 24h",
            "Create simple offer",
            "Find first customer",
            "Deliver manually",
            "Automate later"
        ]

    # 📊 PROFIT SCORE SYSTEM
    def profit_score(self, topic):

        scores = {
            "ai_tools": 0.95,
            "marketing": 0.85,
            "fitness": 0.70,
            "general": 0.50
        }

        return scores.get(topic, 0.5)