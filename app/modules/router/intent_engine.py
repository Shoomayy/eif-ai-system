class IntentEngine:

    def analyze(self, text: str):

        text = text.lower()

        scores = {
            "organization": sum(w in text for w in ["organization", "company", "team", "structure"]),
            "execution": sum(w in text for w in ["build", "plan", "startup", "roadmap", "execute"]),
            "general": 1
        }

        intent = max(scores, key=scores.get)

        return intent, scores