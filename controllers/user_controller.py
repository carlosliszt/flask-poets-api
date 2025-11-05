from flask import request, jsonify
from services.user_service import UserService

class UserController:

    @staticmethod
    def get_all():
        try:
            users = UserService.get_all()

            return jsonify({
                'success': True,
                'data': users,
                'count': len(users)
            }), 200

        except Exception as e:
            return jsonify({
                'success': False,
                'message': f'Erro ao buscar usuários: {str(e)}'
            }), 500

    @staticmethod
    def get_by_id(user_id):
        try:
            user = UserService.get_by_id(user_id)

            return jsonify({
                'success': True,
                'data': user
            }), 200

        except ValueError as e:
            return jsonify({
                'success': False,
                'message': str(e)
            }), 404
        except Exception as e:
            return jsonify({
                'success': False,
                'message': f'Erro ao buscar usuário: {str(e)}'
            }), 500

    @staticmethod
    def update(user_id):
        try:
            data = request.get_json()
            user = UserService.update(user_id, data)

            return jsonify({
                'success': True,
                'message': 'Usuário atualizado com sucesso',
                'data': user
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
                'message': f'Erro ao atualizar usuário: {str(e)}'
            }), 500

    @staticmethod
    def delete(user_id):
        try:
            UserService.delete(user_id)

            return jsonify({
                'success': True,
                'message': 'Usuário deletado com sucesso'
            }), 200

        except ValueError as e:
            return jsonify({
                'success': False,
                'message': str(e)
            }), 404
        except Exception as e:
            return jsonify({
                'success': False,
                'message': f'Erro ao deletar usuário: {str(e)}'
            }), 500

