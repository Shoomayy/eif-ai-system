from app.youtube_system.learning.learning_loop import LearningLoop


class ShortsEngine:

    def __init__(self):

        self.memory = LearningLoop()

    def generate(self, analysis):

        shorts = []

        for item in analysis:

            topic = item["topic"]
            emotion = item["emotion"]
            hook_style = item["hook_style"]
            score = item["virality_score"]

            shorts.append({
                "topic": topic,
                "hook": self.generate_hook(topic, hook_style, emotion),

                "script": [
                    f"This is why {topic} matters...",
                    "Most people fail because they ignore this...",
                    f"If you fix {topic}, everything changes..."
                ],

                "title": f"{topic} will change your life",

                "virality_score": score
            })

        return {
            "shorts": shorts
        }

    def generate_hook(self, topic, hook_style, emotion):

        if emotion == "fear":
            return f"You are losing because of {topic}..."

        if hook_style == "curiosity":
            return f"NOBODY explains {topic} like this..."

        return f"This will change your view of {topic}..."