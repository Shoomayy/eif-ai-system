class LearningStore:

    def __init__(self):
        self.stats = {
            "execution": 0,
            "organization": 0,
            "general": 0
        }

    def record(self, engine: str, success: bool):

        key = engine.lower()

        if key not in self.stats:
            self.stats[key] = 0

        if success:
            self.stats[key] += 1
        else:
            self.stats[key] -= 0.5

        # clamp values
        for k in self.stats:
            self.stats[k] = max(-5, min(10, self.stats[k]))

    def get(self):
        return self.stats