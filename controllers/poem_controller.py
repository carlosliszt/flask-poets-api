from flask import request, jsonify
from services.poem_service import PoemService

class PoemController:

    @staticmethod
    def get_all():
        try:
            poems = PoemService.get_all()

            return jsonify({
                'success': True,
                'data': poems,
                'count': len(poems)
            }), 200

        except Exception as e:
            return jsonify({
                'success': False,
                'message': f'Erro ao buscar poemas: {str(e)}'
            }), 500

    @staticmethod
    def get_by_id(poem_id):
        try:
            poem = PoemService.get_by_id(poem_id)

            return jsonify({
                'success': True,
                'data': poem
            }), 200

        except ValueError as e:
            return jsonify({
                'success': False,
                'message': str(e)
            }), 404
        except Exception as e:
            return jsonify({
                'success': False,
                'message': f'Erro ao buscar poema: {str(e)}'
            }), 500

    @staticmethod
    def create():
        try:
            data = request.get_json()
            poem = PoemService.create(data)

            return jsonify({
                'success': True,
                'message': 'Poema criado com sucesso',
                'data': poem
            }), 201

        except ValueError as e:
            return jsonify({
                'success': False,
                'message': str(e)
            }), 400
        except Exception as e:
            return jsonify({
                'success': False,
                'message': f'Erro ao criar poema: {str(e)}'
            }), 500

    @staticmethod
    def update(poem_id):
        try:
            data = request.get_json()
            poem = PoemService.update(poem_id, data)

            return jsonify({
                'success': True,
                'message': 'Poema atualizado com sucesso',
                'data': poem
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
                'message': f'Erro ao atualizar poema: {str(e)}'
            }), 500

    @staticmethod
    def delete(poem_id):
        try:
            PoemService.delete(poem_id)

            return jsonify({
                'success': True,
                'message': 'Poema deletado com sucesso'
            }), 200

        except ValueError as e:
            return jsonify({
                'success': False,
                'message': str(e)
            }), 404
        except Exception as e:
            return jsonify({
                'success': False,
                'message': f'Erro ao deletar poema: {str(e)}'
            }), 500

