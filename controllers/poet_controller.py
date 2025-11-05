from flask import request, jsonify
from services.poet_service import PoetService

class PoetController:

    @staticmethod
    def get_all():
        try:
            poets = PoetService.get_all()

            return jsonify({
                'success': True,
                'data': poets,
                'count': len(poets)
            }), 200

        except Exception as e:
            return jsonify({
                'success': False,
                'message': f'Erro ao buscar poetas: {str(e)}'
            }), 500

    @staticmethod
    def get_by_id(poet_id):
        try:
            poet = PoetService.get_by_id(poet_id)

            return jsonify({
                'success': True,
                'data': poet
            }), 200

        except ValueError as e:
            return jsonify({
                'success': False,
                'message': str(e)
            }), 404
        except Exception as e:
            return jsonify({
                'success': False,
                'message': f'Erro ao buscar poeta: {str(e)}'
            }), 500

    @staticmethod
    def get_with_books(poet_id):
        try:
            poet = PoetService.get_with_books(poet_id)

            return jsonify({
                'success': True,
                'data': poet
            }), 200

        except ValueError as e:
            return jsonify({
                'success': False,
                'message': str(e)
            }), 404
        except Exception as e:
            return jsonify({
                'success': False,
                'message': f'Erro ao buscar poeta: {str(e)}'
            }), 500

    @staticmethod
    def create():
        try:
            data = request.get_json()
            poet = PoetService.create(data)

            return jsonify({
                'success': True,
                'message': 'Poeta criado com sucesso',
                'data': poet
            }), 201

        except ValueError as e:
            return jsonify({
                'success': False,
                'message': str(e)
            }), 400
        except Exception as e:
            return jsonify({
                'success': False,
                'message': f'Erro ao criar poeta: {str(e)}'
            }), 500

    @staticmethod
    def update(poet_id):
        try:
            data = request.get_json()
            poet = PoetService.update(poet_id, data)

            return jsonify({
                'success': True,
                'message': 'Poeta atualizado com sucesso',
                'data': poet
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
                'message': f'Erro ao atualizar poeta: {str(e)}'
            }), 500

    @staticmethod
    def delete(poet_id):
        try:
            PoetService.delete(poet_id)

            return jsonify({
                'success': True,
                'message': 'Poeta deletado com sucesso'
            }), 200

        except ValueError as e:
            return jsonify({
                'success': False,
                'message': str(e)
            }), 404
        except Exception as e:
            return jsonify({
                'success': False,
                'message': f'Erro ao deletar poeta: {str(e)}'
            }), 500

