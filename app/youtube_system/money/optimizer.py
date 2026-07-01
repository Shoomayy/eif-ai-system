class MoneyOptimizer:

    def analyze(self, viral_data):

        results = []

        for item in viral_data:

            topic = item.get("topic", "general")
            score = item.get("virality_score", 0.5)

            results.append({
                "topic": topic,
                "score": score,

                # 💰 MONEY INTELLIGENCE
                "best_income_model": self.best_model(topic, score),
                "strategy": self.strategy(topic),
                "priority": self.priority(score)
            })

        return {
            "status": "MONEY OPTIMIZER ACTIVE",
            "results": results
        }

    # 💰 PICK BEST BUSINESS MODEL
    def best_model(self, topic, score):

        if score > 0.8:
            return "YouTube Shorts Automation Channel"

        if topic == "money":
            return "Affiliate Marketing System"

        if topic == "self_improvement":
            return "Digital Products"

        return "Content + Ads Revenue"

    # 🚀 STRATEGY
    def strategy(self, topic):

        return [
            "Pick ONE niche",
            "Create simple offer",
            "Post daily Shorts",
            "Grow audience",
            "Monetize traffic"
        ]

    # 📊 PRIORITY SYSTEM
    def priority(self, score):

        if score > 0.75:
            return "HIGH"

        if score > 0.5:
            return "MEDIUM"

        return "LOW"