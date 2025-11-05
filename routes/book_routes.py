from flask import Blueprint
from controllers.book_controller import BookController
from middlewares import auth_required

book_bp = Blueprint('books', __name__)

@book_bp.route('', methods=['GET'])
def get_all_books():
    return BookController.get_all()

@book_bp.route('/<int:book_id>', methods=['GET'])
def get_book_by_id(book_id):
    return BookController.get_by_id(book_id)

@book_bp.route('/<int:book_id>/poems', methods=['GET'])
def get_book_with_poems(book_id):
    return BookController.get_with_poems(book_id)

@book_bp.route('', methods=['POST'])
@auth_required
def create_book():
    return BookController.create()

@book_bp.route('/<int:book_id>', methods=['PUT'])
@auth_required
def update_book(book_id):
    return BookController.update(book_id)

@book_bp.route('/<int:book_id>', methods=['DELETE'])
@auth_required
def delete_book(book_id):
    return BookController.delete(book_id)
