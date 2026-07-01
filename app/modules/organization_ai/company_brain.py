class CompanyBrain:

    def __init__(self):

        self.structure = {
            "planner": {"weight": 1.0},
            "analyst": {"weight": 1.0},
            "builder": {"weight": 1.0}
        }

    # -------------------------
    # OBSERVE PERFORMANCE
    # -------------------------
    def observe(self, results):

        for agent in results:

            name = agent["agent"]
            score = agent["score"]

            if score > 0.8:
                self.structure[name]["weight"] += 0.1
            else:
                self.structure[name]["weight"] -= 0.05

        # clamp weights
        for k in self.structure:
            self.structure[k]["weight"] = max(0.1, min(2.0, self.structure[k]["weight"]))

    # -------------------------
    # ORGANIZATION DECISION
    # -------------------------
    def decide_structure(self):

        best = max(self.structure, key=lambda x: self.structure[x]["weight"])

        return {
            "best_agent": best,
            "structure": self.structure
        }