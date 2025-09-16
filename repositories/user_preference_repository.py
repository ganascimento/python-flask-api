from models.user_preference import UserPreference
from db import db

class UserPreferenceRepository:
    def create(self, user_id, learning_language, native_language, level):
        pref = UserPreference(user_id=user_id, learning_language=learning_language, native_language=native_language, level=level)
        db.session.add(pref)
        db.session.commit()
        return pref

    def get_by_id(self, pref_id) -> UserPreference:
        return UserPreference.query.get(pref_id)

    def get_by_user(self, user_id) -> UserPreference:
        return UserPreference.query.filter_by(user_id=user_id).first()

    def update(self, pref_id, learning_language, native_language, level):
        pref = UserPreference.query.get(pref_id)
        pref.learning_language = learning_language
        pref.native_language = native_language
        pref.level = level

        db.session.commit()
        return pref

    def delete(self, pref_id):
        pref = UserPreference.query.get(pref_id)
        if not pref:
            return False
        db.session.delete(pref)
        db.session.commit()
        return True