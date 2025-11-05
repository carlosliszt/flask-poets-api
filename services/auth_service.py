import jwt
import bcrypt
from datetime import datetime, timedelta
from config import Config
from dao.user_dao import UserDAO
from models.user import User

class AuthService:

    @staticmethod
    def register(username, email, password):
        if not username or not email or not password:
            raise ValueError('Username, email e senha são obrigatórios')

        existing_username = UserDAO.find_by_username(username)
        if existing_username:
            raise ValueError('Username já cadastrado')

        existing_email = UserDAO.find_by_email(email)
        if existing_email:
            raise ValueError('Email já cadastrado')

        hashed_password = bcrypt.hashpw(
            password.encode('utf-8'),
            bcrypt.gensalt()
        ).decode('utf-8')

        user_data = {
            'username': username,
            'email': email,
            'password': hashed_password
        }

        user_id = UserDAO.create(user_data)

        token = AuthService.generate_token(user_id, username)

        return {
            'token': token,
            'user': {
                'id': user_id,
                'username': username,
                'email': email
            }
        }

    @staticmethod
    def login(username, password):
        if not username or not password:
            raise ValueError('Username e senha são obrigatórios')

        user_data = UserDAO.find_by_username(username)
        if not user_data:
            raise ValueError('Credenciais inválidas')

        user = User.from_dict(user_data)

        if not bcrypt.checkpw(password.encode('utf-8'), user_data['password'].encode('utf-8')):
            raise ValueError('Credenciais inválidas')

        token = AuthService.generate_token(user.id, user.username)

        return {
            'token': token,
            'user': user.to_dict()
        }

    @staticmethod
    def get_current_user(user_id):
        user_data = UserDAO.find_by_id(user_id)
        if not user_data:
            raise ValueError('Usuário não encontrado')

        user = User.from_dict(user_data)
        return user.to_dict()

    @staticmethod
    def generate_token(user_id, username):
        return jwt.encode({
            'id': user_id,
            'username': username,
            'exp': datetime.utcnow() + timedelta(seconds=Config.JWT_EXPIRES_IN)
        }, Config.JWT_SECRET, algorithm='HS256')

    @staticmethod
    def verify_token(token):
        try:
            payload = jwt.decode(token, Config.JWT_SECRET, algorithms=['HS256'])
            return payload
        except jwt.ExpiredSignatureError:
            raise ValueError('Token expirado')
        except jwt.InvalidTokenError:
            raise ValueError('Token inválido')

