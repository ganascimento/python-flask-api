from sqlalchemy import Column, Integer, Date, ForeignKey, Boolean
from db import db

class Task(db.Model):
    __tablename__ = 'tasks'

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey('users.id'), nullable=False)
    date = Column(Date, nullable=False)
    read = Column(Boolean, nullable=False)
    write = Column(Boolean, nullable=False)
    new_words = Column(Boolean, nullable=False)
    speak = Column(Boolean, nullable=False)

    user = db.relationship('User', back_populates='tasks')
    dictionaries = db.relationship('Dictionary', back_populates='task')
    articles = db.relationship('Article', back_populates='task')
