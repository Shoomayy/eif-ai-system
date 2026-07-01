from app.core.cognitive.cognitive_engine import CognitiveEngine
from app.money_system.money_engine import MoneyEngine
from app.youtube_system.analysis.engine import ViralEngine
from app.youtube_system.content.content_engine import ContentEngine


class AutoPilot:

    def __init__(self):

        self.brain = CognitiveEngine()
        self.money = MoneyEngine()
        self.viral = ViralEngine()
        self.content = ContentEngine()

    def run(self, user_input: str):

        if not user_input:
            return {"error": "no_input_provided"}

        # 🧠 Brain
        brain_output = self.brain.process(user_input)

        # 💰 Money
        money_output = self.money.process(user_input)

        # 📺 Viral
        viral_output = self.viral.analyze([
            {"title": user_input}
        ])

        # 📲 Content
        content_output = self.content.generate(viral_output)

        return {
            "status": "SAFE_AUTOPILOT_CLOUD_MODE",

            "input": user_input,

            "brain": brain_output,
            "money": money_output,
            "viral": viral_output,
            "content": content_output
        }