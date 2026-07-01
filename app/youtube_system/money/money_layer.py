class MoneyLayer:

    def analyze(self, video):

        topic = video["topic"]
        score = video["viral_score"]

        return {
            "topic": topic,
            "viral_score": score,

            # 💰 INCOME STRATEGY ENGINE
            "income_paths": self.income_paths(topic),

            # 🚀 FASTEST WAY TO MONEY
            "fastest_method": self.income_paths(topic)[0],

            # ⚙️ EXACT ACTION PLAN
            "execution_plan": self.execution_plan(topic)
        }

    def income_paths(self, topic):

        return [
            f"Start YouTube channel around {topic}",
            f"Sell digital ebook: '{topic} Blueprint'",
            f"Affiliate products related to {topic}",
            f"Coaching / consulting on {topic}",
            f"Build SaaS tool for {topic}"
        ]

    def execution_plan(self, topic):

        return [
            "Pick ONE income method (do not overthink)",
            "Create simple offer in 1 day",
            "Post content daily",
            "Get first 1–3 users manually",
            "Scale what works"
        ]