from dao.poem_dao import PoemDAO
from dao.book_dao import BookDAO
from models.poem import Poem

class PoemService:

    @staticmethod
    def get_all():
        poems_data = PoemDAO.get_all()
        return [Poem.from_dict(p).to_dict() for p in poems_data]

    @staticmethod
    def get_by_id(poem_id):
        poem_data = PoemDAO.find_by_id(poem_id)
        if not poem_data:
            raise ValueError('Poema não encontrado')

        poem = Poem.from_dict(poem_data)
        return poem.to_dict()

    @staticmethod
    def create(data):
        if not data.get('title') or not data.get('book_id') or not data.get('content'):
            raise ValueError('Título, livro e conteúdo são obrigatórios')

        book = BookDAO.find_by_id(data.get('book_id'))
        if not book:
            raise ValueError('Livro não encontrado')

        existing_poem = PoemDAO.find_by_title_and_book(data.get('title'), data.get('book_id'))
        if existing_poem:
            raise ValueError('Este livro já possui um poema com este título')

        poem_id = PoemDAO.create(data)
        return PoemService.get_by_id(poem_id)

    @staticmethod
    def update(poem_id, data):
        existing_poem = PoemDAO.find_by_id(poem_id)
        if not existing_poem:
            raise ValueError('Poema não encontrado')

        if not data.get('title') or not data.get('book_id') or not data.get('content'):
            raise ValueError('Título, livro e conteúdo são obrigatórios')

        PoemDAO.update(poem_id, data)
        return PoemService.get_by_id(poem_id)

    @staticmethod
    def delete(poem_id):
        existing_poem = PoemDAO.find_by_id(poem_id)
        if not existing_poem:
            raise ValueError('Poema não encontrado')

        PoemDAO.delete(poem_id)
        return True

