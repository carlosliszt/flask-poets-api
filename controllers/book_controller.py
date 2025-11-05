from flask import request, jsonify
from services.book_service import BookService

class BookController:

    @staticmethod
    def get_all():
        try:
            books = BookService.get_all()

            return jsonify({
                'success': True,
                'data': books,
                'count': len(books)
            }), 200

        except Exception as e:
            return jsonify({
                'success': False,
                'message': f'Erro ao buscar livros: {str(e)}'
            }), 500

    @staticmethod
    def get_by_id(book_id):
        try:
            book = BookService.get_by_id(book_id)

            return jsonify({
                'success': True,
                'data': book
            }), 200

        except ValueError as e:
            return jsonify({
                'success': False,
                'message': str(e)
            }), 404
        except Exception as e:
            return jsonify({
                'success': False,
                'message': f'Erro ao buscar livro: {str(e)}'
            }), 500

    @staticmethod
    def get_with_poems(book_id):
        try:
            book = BookService.get_with_poems(book_id)

            return jsonify({
                'success': True,
                'data': book
            }), 200

        except ValueError as e:
            return jsonify({
                'success': False,
                'message': str(e)
            }), 404
        except Exception as e:
            return jsonify({
                'success': False,
                'message': f'Erro ao buscar livro: {str(e)}'
            }), 500

    @staticmethod
    def create():
        try:
            data = request.get_json()
            book = BookService.create(data)

            return jsonify({
                'success': True,
                'message': 'Livro criado com sucesso',
                'data': book
            }), 201

        except ValueError as e:
            return jsonify({
                'success': False,
                'message': str(e)
            }), 400
        except Exception as e:
            return jsonify({
                'success': False,
                'message': f'Erro ao criar livro: {str(e)}'
            }), 500

    @staticmethod
    def update(book_id):
        try:
            data = request.get_json()
            book = BookService.update(book_id, data)

            return jsonify({
                'success': True,
                'message': 'Livro atualizado com sucesso',
                'data': book
            }), 200

        except ValueError as e:
            status_code = 404 if 'não encontrado' in str(e) else 400
            return jsonify({
                'success': False,
                'message': str(e)
            }), status_code
        except Exception as e:
            return jsonify({
                'success': False,
                'message': f'Erro ao atualizar livro: {str(e)}'
            }), 500

    @staticmethod
    def delete(book_id):
        try:
            BookService.delete(book_id)

            return jsonify({
                'success': True,
                'message': 'Livro deletado com sucesso'
            }), 200

        except ValueError as e:
            return jsonify({
                'success': False,
                'message': str(e)
            }), 404
        except Exception as e:
            return jsonify({
                'success': False,
                'message': f'Erro ao deletar livro: {str(e)}'
            }), 500

