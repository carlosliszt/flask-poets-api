import jwt
from functools import wraps
from flask import request, jsonify
from config import Config

def auth_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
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

        try:
            payload = jwt.decode(token, Config.JWT_SECRET, algorithms=['HS256'])
            request.user_id = payload.get('id')
            request.user_email = payload.get('email')
            request.user_username = payload.get('username')

            if not request.user_id:
                return jsonify({
                    'success': False,
                    'message': 'Token inválido - ID do usuário não encontrado'
                }), 401

        except jwt.ExpiredSignatureError:
            return jsonify({
                'success': False,
                'message': 'Token expirado'
            }), 401
        except jwt.InvalidTokenError:
            return jsonify({
                'success': False,
                'message': 'Token inválido'
            }), 401
        except KeyError as e:
            return jsonify({
                'success': False,
                'message': f'Token inválido - campo obrigatório ausente: {str(e)}'
            }), 401

        return f(*args, **kwargs)

    return decorated_function

