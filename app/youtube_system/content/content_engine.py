from app.youtube_system.content.shorts_engine import ShortsEngine


class ContentEngine:

    def __init__(self):

        self.shorts = ShortsEngine()

    def process(self, request: str):

        if not request:
            return {"error": "empty_request"}

        # 🧠 fake analysis format for now
        analysis = [
            {
                "topic": "discipline",
                "emotion": "motivation",
                "hook_style": "curiosity",
                "virality_score": 0.7
            },
            {
                "topic": "money",
                "emotion": "desire",
                "hook_style": "fear",
                "virality_score": 0.85
            }
        ]

        return self.shorts.generate(analysis)