from sqlalchemy import Column, Integer, String, ForeignKey, UniqueConstraint
from db import db

class Dictionary(db.Model):
    __tablename__ = 'dictionaries'
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey('users.id'), nullable=False)
    task_id = Column(Integer, ForeignKey('tasks.id'), nullable=False)

    word = Column(String(50), unique=False, nullable=False)
    meaning = Column(String(100), unique=False, nullable=False)
    translation = Column(String(50), unique=False, nullable=False)
    language = Column(String(5), unique=False, nullable=False)

    __table_args__ = (
        UniqueConstraint('user_id', 'word', name='uq_user_word'),
    )

    user = db.relationship('User', back_populates='dictionaries')
    task = db.relationship('Task', back_populates='dictionaries')