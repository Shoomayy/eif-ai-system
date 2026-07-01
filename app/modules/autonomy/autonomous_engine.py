class AutonomousEngine:

    def __init__(self):
        self.active_goals = {}

    def set_goal(self, user_id: str, goal: str):

        self.active_goals[user_id] = {
            "goal": goal,
            "status": "active",
            "steps_completed": [],
            "next_step": self.break_into_steps(goal)
        }

        return self.active_goals[user_id]

    def break_into_steps(self, goal: str):

        goal = goal.lower()

        if "startup" in goal or "build" in goal:
            return [
                "Research market",
                "Define product",
                "Create MVP",
                "Test product",
                "Launch"
            ]

        return [
            "Understand goal",
            "Plan execution",
            "Take action"
        ]

    def progress(self, user_id: str, step_done: str):

        if user_id not in self.active_goals:
            return None

        self.active_goals[user_id]["steps_completed"].append(step_done)

        remaining = [
            step for step in self.active_goals[user_id]["next_step"]
            if step not in self.active_goals[user_id]["steps_completed"]
        ]

        self.active_goals[user_id]["next_step"] = remaining

        return self.active_goals[user_id]

    def get_state(self, user_id: str):

        return self.active_goals.get(user_id, None)