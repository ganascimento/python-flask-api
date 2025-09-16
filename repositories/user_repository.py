from models.user import User
from db import db
from sqlalchemy import select
from sqlalchemy.orm import aliased

from models.user_preference import UserPreference

prefUP = aliased(UserPreference)

class UserRepository:
    def create(self, name, username, password):
        user = User(name=name, username=username, password=password)
        db.session.add(user)
        db.session.commit()
        return user

    def get_by_id(self, user_id) -> User:
        query = select(User.name, User.username, prefUP.native_language, prefUP.learning_language, prefUP.level).join(prefUP, User.userPreferences).filter(User.id == user_id)
        return db.session.execute(query).first()
    
    def get_user_auth_data_by_Id(self, user_id) -> User:
        query = select(User.username, User.password).filter(User.id == user_id)
        return db.session.execute(query).first()
    
    def get_by_username(self, username) -> User:
        return User.query.filter_by(username=username).first()

    def update(self, user_id, **kwargs) -> User:
        user = User.query.get(user_id)

        for key, value in kwargs.items():
            if hasattr(user, key):
                setattr(user, key, value)
        db.session.commit()
        return user

    def delete(self, user_id):
        user = User.query.get(user_id)
        db.session.delete(user)
        db.session.commit()