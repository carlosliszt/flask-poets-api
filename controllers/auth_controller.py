from flask import request, jsonify
from services.auth_service import AuthService

class AuthController:

    @staticmethod
    def register():
        try:
            data = request.get_json()

            result = AuthService.register(
                username=data.get('username'),
                email=data.get('email'),
                password=data.get('password')
            )

            return jsonify({
                'success': True,
                'message': 'Usuário registrado com sucesso',
                'data': result
            }), 201

        except ValueError as e:
            return jsonify({
                'success': False,
                'message': str(e)
            }), 400
        except Exception as e:
            return jsonify({
                'success': False,
                'message': f'Erro ao registrar usuário: {str(e)}'
            }), 500

    @staticmethod
    def login():
        try:
            data = request.get_json()

            result = AuthService.login(
                username=data.get('username'),
                password=data.get('password')
            )

            return jsonify({
                'success': True,
                'message': 'Login realizado com sucesso',
                'data': result
            }), 200

        except ValueError as e:
            return jsonify({
                'success': False,
                'message': str(e)
            }), 401
        except Exception as e:
            return jsonify({
                'success': False,
                'message': f'Erro ao fazer login: {str(e)}'
            }), 500

    @staticmethod
    def get_current_user():
        try:
            token = None

            if 'Authorization' in request.headers:
                auth_header = request.headers['Authorization']
                try:
                    token = auth_header.split(' ')[1]
                except IndexError:
                    return jsonify({
                        'success': False,
                        'message': 'Token inválido'
                    }), 401

            if not token:
                return jsonify({
                    'success': False,
                    'message': 'Token não fornecido'
                }), 401

            payload = AuthService.verify_token(token)
            user = AuthService.get_current_user(payload['id'])

            return jsonify({
                'success': True,
                'data': user
            }), 200

        except ValueError as e:
            return jsonify({
                'success': False,
                'message': str(e)
            }), 401
        except Exception as e:
            return jsonify({
                'success': False,
                'message': f'Erro ao buscar usuário: {str(e)}'
            }), 500

