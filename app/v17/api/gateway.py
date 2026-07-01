from app.v17.core.celery_app import process_ai_task


class Gateway:

    def send(self, request: str):

        task = process_ai_task.delay(request)

        return {
            "task_id": task.id,
            "status": "queued"
        }