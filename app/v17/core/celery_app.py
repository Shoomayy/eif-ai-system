from celery import Celery
from app.v19.db.task_store import TaskStore

task_store = TaskStore()

celery_app = Celery(
    "ai_system",
    broker="redis://localhost:6379/0",
    backend="redis://localhost:6379/0"
)


@celery_app.task
def process_ai_task(data):

    result = {
        "status": "completed",
        "input": data,
        "output": f"processed: {data}"
    }

    # 🧠 SAVE TO DATABASE
    task_store.add_task(result)

    return result