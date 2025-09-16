from typing import List
from models.dictionary import Dictionary
from db import db

class DictionaryRepository:
    def create(self, word, meaning, language, user_id, **kwargs):
        entry = Dictionary(word=word, meaning=meaning, language=language, user_id=user_id, **kwargs)
        db.session.add(entry)
        db.session.commit()
        return entry

    def get_by_id(self, entry_id) -> Dictionary:
        return Dictionary.query.get(entry_id)
    
    def get_by_user(self, user_id) -> List[Dictionary]:
        return Dictionary.query.filter_by(user_id=user_id).all()

    def delete(self, entry_id):
        entry = Dictionary.query.get(entry_id)
        if not entry:
            return False
        db.session.delete(entry)
        db.session.commit()
        return True
