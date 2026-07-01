class LearningEngine:

    def __init__(self):
        self.weights = {
            "execution": 1.0,
            "organization": 1.0,
            "general": 1.0
        }

    def update(self, intent: str, success: bool):

        if success:
            self.weights[intent] = self.weights.get(intent, 1.0) + 0.1
        else:
            self.weights[intent] = self.weights.get(intent, 1.0) - 0.05

        # clamp values
        for k in self.weights:
            self.weights[k] = max(0.1, min(2.0, self.weights[k]))

    def get(self):
        return self.weights