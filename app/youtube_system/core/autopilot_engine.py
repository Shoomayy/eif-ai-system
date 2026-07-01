
from app.core.cognitive.cognitive_engine import CognitiveEngine
from app.money_system.money_engine import MoneyEngine
from app.youtube_system.analysis.engine import ViralEngine
from app.youtube_system.content.shorts_engine import ShortsEngine
from app.youtube_system.upload.youtube_real_uploader import YouTubeRealUploader


class AutoPilot:

    def __init__(self):

        # 🔑 GLOBAL API KEY PLACEHOLDER (YOUR RULE)
        self.api_key = "AIzaSyCPDleunSWro9hPMhZ2lSTJ_nJhgYKeCGc"

        # 🧠 CORE SYSTEMS
        self.brain = CognitiveEngine()
        self.money = MoneyEngine()
        self.viral = ViralEngine()
        self.content = ShortsEngine()

        # 🚀 UPLOADER (SIMULATED FOR NOW)
        self.uploader = YouTubeRealUploader()

    # =========================
    # FULL AUTOPILOT PIPELINE
    # =========================
    def run(self, user_input: str):

        if not user_input:
            return {
                "error": "no_input_provided"
            }

        # 🧠 STEP 1 — BRAIN ANALYSIS
        brain_output = self.brain.process(user_input)

        # 💰 STEP 2 — MONEY ENGINE
        money_output = self.money.process(user_input)

        # 📺 STEP 3 — VIRAL INTELLIGENCE
        viral_output = self.viral.run()

        # 📲 STEP 4 — CONTENT GENERATION
        content_output = self.content.generate(viral_output["analysis"])

        # 🚀 STEP 5 — UPLOAD (SAFE MODE)
        upload_output = {
            "status": "UPLOAD READY (SIMULATED)",
            "api_key_used": "AIzaSyCPDleunSWro9hPMhZ2lSTJ_nJhgYKeCGc",
            "note": "Real upload requires OAuth + video file (next step)"
        }

        # =========================
        # FINAL OUTPUT
        # =========================
        return {
            "status": "FULL AUTOPILOT ACTIVE",

            "input": user_input,

            "api_key": "AIzaSyCPDleunSWro9hPMhZ2lSTJ_nJhgYKeCGc",

            "brain": brain_output,
            "money": money_output,
            "viral": viral_output,
            "content": content_output,
            "upload": upload_output
        }