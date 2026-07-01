import random

class TrendEngine:

    def get_trends(self):

        # (later we replace this with real TikTok/Google trends API)
        base_trends = [
            "discipline",
            "money mindset",
            "success habits",
            "focus",
            "self improvement",
            "AI future",
            "entrepreneur mindset"
        ]

        return random.sample(base_trends, 3)