from repositories.user_repository import UserRepository
from repositories.user_preference_repository import UserPreferenceRepository
from utils.auth_utils import generate_token
from utils.password_utils import hash_password
from utils.password_utils import check_password

class UserService:
    def __init__(self):
        self.user_repository = UserRepository()
        self.pref_repository = UserPreferenceRepository()

    def get(self, user_id):
        user = self.user_repository.get_by_id(user_id)
        if hasattr(user, '_mapping'):
            user = dict(user._mapping)
            
        return user

    def create(self, name, username, password, learning_language, native_language, level):
        username = username.lower()

        exists_user = self.user_repository.get_by_username(username)
        if exists_user:
            raise Exception("Usuário já existe!")

        hashed_password = hash_password(password)
        user = self.user_repository.create(name, username, hashed_password)
        self.pref_repository.create(user.id, learning_language, native_language, level)
        token = generate_token(user.id)
        return user, token

    def update(self, user_id, name, learning_language, native_language, level):
        user = self.user_repository.update(user_id, name=name)
        self.pref_repository.update(
            user.userPreferences.id,
            learning_language,
            native_language,
            level
        )

        return user
    
    def change_password(self, user_id, current_password, new_password):
        user = self.user_repository.get_user_auth_data_by_Id(user_id)
        if not user or not check_password(current_password, user.password):
            raise Exception('Error to change password')
        
        hashed_password = hash_password(new_password)
        self.user_repository.update(user_id, password=hashed_password)
