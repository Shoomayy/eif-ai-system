from celery.result import AsyncResult
from app.v17.core.celery_app import celery_app


class StatusAPI:

    def get_status(self, task_id: str):

        result = AsyncResult(task_id, app=celery_app)

        return {
            "task_id": task_id,
            "status": result.status,
            "result": result.result if result.ready() else None
        }