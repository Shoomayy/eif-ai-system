class LoopEngine:

    def run(self, goal: str, agent_output: dict):

        steps = agent_output.get("tasks", [])

        history = []
        progress = 0

        for step in steps:

            # simulate execution
            result = f"completed: {step}"

            history.append({
                "step": step,
                "result": result
            })

            progress += 1

        completion_score = progress / len(steps) if steps else 0

        return {
            "goal": goal,
            "progress": progress,
            "completion_score": round(completion_score, 2),
            "history": history,
            "status": "completed" if completion_score == 1 else "partial"
        }