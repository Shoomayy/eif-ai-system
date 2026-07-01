import threading
import time


class TaskWorker:

    def __init__(self):
        self.queue = []
        self.running = False

    # -------------------------
    # ADD TASK TO QUEUE
    # -------------------------
    def add_task(self, task):

        self.queue.append(task)

        if not self.running:
            self.start()

    # -------------------------
    # START BACKGROUND LOOP
    # -------------------------
    def start(self):

        self.running = True

        thread = threading.Thread(target=self.run)
        thread.start()

    # -------------------------
    # PROCESS TASKS CONTINUOUSLY
    # -------------------------
    def run(self):

        while True:

            if len(self.queue) == 0:
                time.sleep(1)
                continue

            task = self.queue.pop(0)

            print(f"[AI WORKER] executing: {task}")

            # simulate execution time
            time.sleep(2)

    # -------------------------
    # GET STATUS
    # -------------------------
    def status(self):

        return {
            "queue_size": len(self.queue),
            "running": self.running
        }