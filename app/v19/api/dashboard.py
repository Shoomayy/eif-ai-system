from app.v19.db.task_store import TaskStore

store = TaskStore()


class DashboardAPI:

    def get_all_tasks(self):

        return {
            "tasks": store.get_all()
        }