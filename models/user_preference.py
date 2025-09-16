from sqlalchemy import Column, Integer, ForeignKey, String
from db import db

class UserPreference(db.Model):
    __tablename__ = 'userPreferences'

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey('users.id'), nullable=False, unique=True)
    learning_language = Column(String(5), nullable=False)
    native_language = Column(String(5), nullable=False)
    level = Column(String(2), nullable=False)

    user = db.relationship('User', back_populates='userPreferences')
