import random


class YouTubeAIEngine:

    def __init__(self, api_key=None):

        # 🔑 API KEY PLACEHOLDER (NOT USED DIRECTLY HERE)
        self.api_key = api_key or "AIzaSyCPDleunSWro9hPMhZ2lSTJ_nJhgYKeCGc"

        self.mode = "READY"

        print("🚀 CORE ENGINE ACTIVE")

    # 🧠 SIMPLE SCORE ENGINE (NO API HERE)
    def score_video(self, title):

        base = random.uniform(0.5, 0.9)

        if "money" in title.lower():
            base += 0.1
        if "discipline" in title.lower():
            base += 0.05

        return round(min(base, 0.99), 2)

    # 🚀 PIPELINE
    def run(self):

        return {
            "status": "CORE ENGINE READY",
            "note": "Use ViralEngine for real YouTube data"
        }