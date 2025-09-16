from datetime import date
from repositories.task_repository import TaskRepository


class TaskService:
    def __init__(self):
        self.task_repository = TaskRepository()

    def get_by_user(self, user_id):
        return self.task_repository.get_by_user(user_id)

    def exists(self, user_id):
        task = self.task_repository.get_by_date(user_id, date.today())
        return task is not None
    
    def create(self, user_id):
        today = date.today()
        task = self.task_repository.get_by_date(user_id, today)
        if task is not None:
            raise Exception("Task created today!")
    
        self.task_repository.create(user_id, today, read=False, write=False, new_words=False, speak=False)