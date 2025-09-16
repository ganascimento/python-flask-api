
from sqlalchemy import Column, Integer, String
from db import db
from models.task import Task
from models.user_preference import UserPreference
from models.dictionary import Dictionary
from models.article import Article

class User(db.Model):
    __tablename__ = 'users'

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(80), unique=False, nullable=False)
    username = Column(String(50), unique=True, nullable=False)
    password = Column(String(512), nullable=False)

    userPreferences = db.relationship('UserPreference', back_populates='user', uselist=False)
    tasks = db.relationship('Task', back_populates='user')
    dictionaries = db.relationship('Dictionary', back_populates='user')
    articles = db.relationship('Article', back_populates='user')
