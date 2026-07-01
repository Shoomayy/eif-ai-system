import threading
import time


class BackgroundWorker:

    def __init__(self):
        self.active_tasks = {}

    def start_goal(self, goal_id: str, plan: list):

        self.active_tasks[goal_id] = {
            "plan": plan,
            "progress": 0,
            "status": "running"
        }

        thread = threading.Thread(target=self.run_loop, args=(goal_id,))
        thread.start()

    def run_loop(self, goal_id: str):

        task = self.active_tasks[goal_id]

        while task["progress"] < len(task["plan"]):

            current_step = task["plan"][task["progress"]]

            print(f"[AI WORKING] {current_step}")

            time.sleep(1)  # simulate thinking/execution

            task["progress"] += 1

        task["status"] = "completed"
        print(f"[AI DONE] Goal {goal_id} completed")

    def get_status(self, goal_id: str):

        return self.active_tasks.get(goal_id, None)