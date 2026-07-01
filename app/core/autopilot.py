from app.core.cognitive.cognitive_engine import CognitiveEngine

from app.money_system.money_engine import MoneyEngine
from app.youtube_system.money.optimizer import MoneyOptimizer

from app.youtube_system.analysis.engine import ViralEngine
from app.youtube_system.content.content_engine import ContentEngine
from app.youtube_system.upload.uploader import YouTubeUploader

from app.youtube_system.upload.channel_router import ChannelRouter


class AutoPilot:

    def __init__(self):

        # 🧠 CORE BRAIN
        self.brain = CognitiveEngine()

        # 💰 MONEY SYSTEM
        self.money = MoneyEngine()
        self.optimizer = MoneyOptimizer()

        # 📺 VIRAL ENGINE
        self.viral = ViralEngine()

        # 📲 CONTENT ENGINE
        self.content = ContentEngine()

        # 🚀 UPLOADER + CHANNEL SYSTEM
        self.uploader = YouTubeUploader()
        self.channels = ChannelRouter()

    # =========================
    # FULL AUTOPILOT PIPELINE
    # =========================
    def run(self, user_input: str, channel_key="motivational"):

        if not user_input:
            return {
                "error": "no_input_provided"
            }

        # 🧠 STEP 1 — BRAIN
        brain_output = self.brain.process(user_input)

        # 💰 STEP 2 — MONEY ENGINE
        money_output = self.money.process(user_input)

        # 📺 STEP 3 — VIRAL ENGINE
        viral_output = self.viral.analyze([
            {"title": user_input}
        ])

        # 📊 STEP 4 — MONEY OPTIMIZER
        optimized_output = self.optimizer.analyze(viral_output)

        # 📲 STEP 5 — CONTENT ENGINE
        content_output = self.content.generate(viral_output)

        # 🚀 STEP 6 — CHANNEL SELECTION
        selected_channel = self.channels.select_channel(channel_key)

        # 🚀 STEP 7 — UPLOAD SYSTEM
        upload_output = self.uploader.upload(
            content_output,
            channel_key=channel_key
        )

        # =========================
        # FINAL OUTPUT
        # =========================
        return {
            "status": "FULL AUTOPILOT ACTIVE",

            "input": user_input,

            "selected_channel": selected_channel,

            "brain": brain_output,
            "money": money_output,

            "viral": viral_output,
            "money_optimized": optimized_output,

            "content": content_output,
            "upload": upload_output
        }