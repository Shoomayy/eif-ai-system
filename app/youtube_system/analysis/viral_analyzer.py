from app.youtube_system.learning.learning_loop import LearningLoop


class ViralAnalyzer:

    def __init__(self):

        self.memory = LearningLoop()

    def analyze(self, videos):

        results = []

        for v in videos:

            title = v["title"]
            topic = self.detect_topic(title)

            score = self.memory.get_intelligence(topic)

            results.append({
                "title": title,
                "topic": topic,
                "emotion": self.detect_emotion(title),
                "hook_style": self.detect_hook(title),

                "virality_score": round(score, 2)
            })

        return results

    def detect_topic(self, title):

        title = title.lower()

        if "money" in title:
            return "money"

        if "discipline" in title:
            return "self_improvement"

        return "general"

    def detect_emotion(self, title):

        title = title.lower()

        if "money" in title:
            return "desire"

        if "fail" in title:
            return "fear"

        return "neutral"

    def detect_hook(self, title):

        title = title.lower()

        if "how" in title:
            return "curiosity"

        if "you" in title:
            return "identity"

        return "generic"