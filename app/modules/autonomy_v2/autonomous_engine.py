import time


class AutonomousEngine:

    def __init__(self):
        self.goals = {}
        self.history = []

    def add_goal(self, user_id: str, goal: str):

        self.goals[user_id] = {
            "goal": goal,
            "status": "active",
            "progress": 0,
            "plan": self.create_plan(goal)
        }

        return self.goals[user_id]

    def create_plan(self, goal: str):

        goal = goal.lower()

        if "startup" in goal or "build" in goal:
            return [
                "Analyze market",
                "Define product",
                "Design MVP",
                "Launch product",
                "Scale business"
            ]

        return [
            "Understand task",
            "Plan steps",
            "Execute"
        ]

    def run_step(self, user_id: str):

        if user_id not in self.goals:
            return None

        goal_data = self.goals[user_id]

        if goal_data["progress"] >= len(goal_data["plan"]):
            goal_data["status"] = "completed"
            return goal_data

        step = goal_data["plan"][goal_data["progress"]]

        # simulate execution
        self.history.append({
            "user": user_id,
            "step": step,
            "result": f"completed: {step}"
        })

        goal_data["progress"] += 1

        return goal_data

    def get_status(self, user_id: str):

        return self.goals.get(user_id, None)