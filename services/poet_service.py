from dao.poet_dao import PoetDAO
from models.poet import Poet

class PoetService:

    @staticmethod
    def get_all():
        poets_data = PoetDAO.get_all()
        return [Poet.from_dict(p).to_dict() for p in poets_data]

    @staticmethod
    def get_by_id(poet_id):
        poet_data = PoetDAO.find_by_id(poet_id)
        if not poet_data:
            raise ValueError('Poeta não encontrado')

        poet = Poet.from_dict(poet_data)
        return poet.to_dict()

    @staticmethod
    def get_with_books(poet_id):
        poet_data = PoetDAO.get_with_books(poet_id)
        if not poet_data:
            raise ValueError('Poeta não encontrado')

        return poet_data

    @staticmethod
    def create(data):
        if not data.get('name'):
            raise ValueError('Nome é obrigatório')

        existing_poet = PoetDAO.find_by_name(data.get('name'))
        if existing_poet:
            raise ValueError('Já existe um poeta com este nome')

        poet_id = PoetDAO.create(data)
        return PoetService.get_by_id(poet_id)

    @staticmethod
    def update(poet_id, data):
        existing_poet = PoetDAO.find_by_id(poet_id)
        if not existing_poet:
            raise ValueError('Poeta não encontrado')

        if not data.get('name'):
            raise ValueError('Nome é obrigatório')

        PoetDAO.update(poet_id, data)
        return PoetService.get_by_id(poet_id)

    @staticmethod
    def delete(poet_id):
        existing_poet = PoetDAO.find_by_id(poet_id)
        if not existing_poet:
            raise ValueError('Poeta não encontrado')

        PoetDAO.delete(poet_id)
        return True

