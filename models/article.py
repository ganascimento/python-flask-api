from sqlalchemy import Column, Integer, String, ForeignKey, UniqueConstraint
from db import db

class Article(db.Model):
    __tablename__ = 'articles'
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey('users.id'), nullable=False)
    task_id = Column(Integer, ForeignKey('tasks.id'), nullable=False)

    text = Column(String, unique=False, nullable=False)
    language = Column(String(5), unique=False, nullable=False)

    __table_args__ = (
        UniqueConstraint('user_id', 'task_id', name='uq_user_task_id'),
    )

    user = db.relationship('User', back_populates='articles')
    task = db.relationship('Task', back_populates='articles')