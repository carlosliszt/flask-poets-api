from dao.book_dao import BookDAO
from dao.poet_dao import PoetDAO
from models.book import Book

class BookService:

    @staticmethod
    def get_all():
        books_data = BookDAO.get_all()
        return [Book.from_dict(b).to_dict() for b in books_data]

    @staticmethod
    def get_by_id(book_id):
        book_data = BookDAO.find_by_id(book_id)
        if not book_data:
            raise ValueError('Livro não encontrado')

        book = Book.from_dict(book_data)
        return book.to_dict()

    @staticmethod
    def get_with_poems(book_id):
        book_data = BookDAO.get_with_poems(book_id)
        if not book_data:
            raise ValueError('Livro não encontrado')

        return book_data

    @staticmethod
    def create(data):
        if not data.get('title') or not data.get('poet_id'):
            raise ValueError('Título e poeta são obrigatórios')

        poet = PoetDAO.find_by_id(data.get('poet_id'))
        if not poet:
            raise ValueError('Poeta não encontrado')

        existing_book = BookDAO.find_by_title_and_poet(data.get('title'), data.get('poet_id'))
        if existing_book:
            raise ValueError('Este poeta já possui um livro com este título')

        book_id = BookDAO.create(data)
        return BookService.get_by_id(book_id)

    @staticmethod
    def update(book_id, data):
        existing_book = BookDAO.find_by_id(book_id)
        if not existing_book:
            raise ValueError('Livro não encontrado')

        if not data.get('title') or not data.get('poet_id'):
            raise ValueError('Título e poeta são obrigatórios')

        BookDAO.update(book_id, data)
        return BookService.get_by_id(book_id)

    @staticmethod
    def delete(book_id):
        existing_book = BookDAO.find_by_id(book_id)
        if not existing_book:
            raise ValueError('Livro não encontrado')

        BookDAO.delete(book_id)
        return True

