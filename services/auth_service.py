from repositories.user_repository import UserRepository
from utils.password_utils import check_password
from utils.auth_utils import generate_token

class AuthService:
    def __init__(self):
        self.user_repository = UserRepository()

    def authenticate(self, username, password):
        user = self.user_repository.get_by_username(username)
        if not user or not check_password(password, user.password):
            raise Exception('User or password incorrect')
        token = generate_token(user.id)
        return token
