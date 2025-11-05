from dao.user_dao import UserDAO
from models.user import User

class UserService:

    @staticmethod
    def get_all():
        users_data = UserDAO.get_all()
        return [User.from_dict(u).to_dict() for u in users_data]

    @staticmethod
    def get_by_id(user_id):
        user_data = UserDAO.find_by_id(user_id)
        if not user_data:
            raise ValueError('Usuário não encontrado')

        user = User.from_dict(user_data)
        return user.to_dict()

    @staticmethod
    def update(user_id, data):
        existing_user = UserDAO.find_by_id(user_id)
        if not existing_user:
            raise ValueError('Usuário não encontrado')

        if not data.get('username') or not data.get('email'):
            raise ValueError('Username e email são obrigatórios')

        UserDAO.update(user_id, data)
        return UserService.get_by_id(user_id)

    @staticmethod
    def delete(user_id):
        existing_user = UserDAO.find_by_id(user_id)
        if not existing_user:
            raise ValueError('Usuário não encontrado')

        UserDAO.delete(user_id)
        return True

