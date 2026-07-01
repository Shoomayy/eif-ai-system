class DecisionEngine:

    def decide(self, intent: str, scores: dict):

        total = sum(scores.values()) or 1

        return {
            "intent": intent,
            "confidence": round(scores[intent] / total, 2),
            "reasoning": scores
        }