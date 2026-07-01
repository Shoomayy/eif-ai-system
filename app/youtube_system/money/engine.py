class MoneyEngine:

    def analyze(self, analysis_data):

        results = []

        for item in analysis_data:

            topic = item.get("topic", "general")
            emotion = item.get("emotion", "neutral")
            score = item.get("virality_score", 0.5)

            results.append({
                "topic": topic,
                "emotion": emotion,
                "score": score,

                # 💰 MONEY LOGIC
                "income_paths": self.income_paths(topic),

                "best_method": self.best_method(topic, score),

                "execution": self.execution(topic)
            })

        return {
            "status": "MONEY SYSTEM ACTIVE",
            "opportunities": results
        }

    def income_paths(self, topic):

        return [
            f"YouTube channel about {topic}",
            f"Sell ebook on {topic}",
            f"Affiliate marketing in {topic}",
            f"Coaching in {topic}"
        ]

    def best_method(self, topic, score):

        if score > 0.8:
            return "YouTube Shorts channel + monetization"

        if topic == "money":
            return "affiliate marketing + finance content"

        return "digital product"

    def execution(self, topic):

        return [
            "Pick one niche",
            "Create simple offer",
            "Post daily Shorts",
            "Grow audience",
            "Monetize traffic"
        ]