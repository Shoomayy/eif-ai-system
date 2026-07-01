import random

class YouTubeShortsAI:

    def get_trends(self):

        return [
            "discipline",
            "money mindset",
            "success habits",
            "self improvement",
            "focus",
            "laziness",
            "entrepreneur mindset"
        ]

    def generate_short(self, topic: str):

        return {
            "topic": topic,

            # 🔥 HOOK (MOST IMPORTANT FOR VIRAL)
            "hook": f"You are failing because of {topic}... listen carefully",

            # 🧠 SCRIPT (8–20 sec structure)
            "script": [
                f"Most people don't understand {topic}.",
                "That's why they stay stuck.",
                f"If you fix {topic}, your life changes completely."
            ],

            # 📺 TITLE (YOUTUBE SEO)
            "title": f"This is why {topic} is destroying your success",

            # 📄 DESCRIPTION
            "description": f"Learn the truth about {topic} and how to fix it instantly.",

            # 🔥 CTA
            "cta": "Follow for daily mindset shifts"
        }

    def run(self):

        trends = self.get_trends()

        videos = []

        for t in trends:
            videos.append(self.generate_short(t))

        return {
            "trends": trends,
            "shorts": videos,
            "status": "ready_for_upload"
        }