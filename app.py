from flask import Flask, jsonify, send_from_directory
from flask_cors import CORS
from config import Config

import os

from routes.auth_routes import auth_bp
from routes.user_routes import user_bp
from routes.poet_routes import poet_bp
from routes.book_routes import book_bp
from routes.poem_routes import poem_bp

def create_app():
    app = Flask(__name__, static_folder='public', static_url_path='')

    CORS(app)

    app.register_blueprint(auth_bp, url_prefix='/api/auth')
    app.register_blueprint(user_bp, url_prefix='/api/users')
    app.register_blueprint(poet_bp, url_prefix='/api/poets')
    app.register_blueprint(book_bp, url_prefix='/api/books')
    app.register_blueprint(poem_bp, url_prefix='/api/poems')

    @app.route('/')
    def serve_frontend():
        return send_from_directory(app.static_folder, 'index.html')

    @app.route('/health')
    def health():
        return jsonify({
            'success': True,
            'status': 'healthy'
        }), 200

    @app.errorhandler(404)
    def not_found(error):
        return jsonify({
            'success': False,
            'message': 'Recurso não encontrado'
        }), 404

    @app.route('/<path:path>')
    def serve_static(path):
        file_path = os.path.join(app.static_folder, path)
        if os.path.exists(file_path):
            return send_from_directory(app.static_folder, path)
        else:
            return send_from_directory(app.static_folder, 'index.html')

    @app.errorhandler(500)
    def internal_error(error):
        return jsonify({
            'success': False,
            'message': 'Erro interno do servidor'
        }), 500

    return app



if __name__ == '__main__':
    app = create_app()
    app.run(
        host='0.0.0.0',
        port=3000,
        debug=Config.DEBUG
    )

