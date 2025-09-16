from git import List
from models.task import Task
from db import db
from sqlalchemy import select

class TaskRepository:
    def create(self, user_id, date, **kwargs):
        task = Task(user_id=user_id, date=date, **kwargs)
        db.session.add(task)
        db.session.commit()
        return task

    def get_by_id(self, task_id) -> Task:
        return Task.query.get(task_id)

    def get_by_user(self, user_id) -> List[Task]:
        query = select(Task.id, Task.date).filter_by(user_id=user_id)
        return db.session.execute(query).all()
    
    def get_by_date(self, user_id, date) -> Task:
        return Task.query.filter_by(user_id=user_id, date=date).first()

    def update(self, task_id, **kwargs):
        task = Task.query.get(task_id)
        if not task:
            return None
        for key, value in kwargs.items():
            if hasattr(task, key):
                setattr(task, key, value)
        db.session.commit()
        return task

    def delete(self, task_id):
        task = Task.query.get(task_id)
        if not task:
            return False
        db.session.delete(task)
        db.session.commit()
        return True
