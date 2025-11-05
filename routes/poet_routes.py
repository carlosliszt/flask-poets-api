from flask import Blueprint
from controllers.poet_controller import PoetController
from middlewares import auth_required

poet_bp = Blueprint('poets', __name__)

@poet_bp.route('', methods=['GET'])
def get_all_poets():
    return PoetController.get_all()

@poet_bp.route('/<int:poet_id>', methods=['GET'])
def get_poet_by_id(poet_id):
    return PoetController.get_by_id(poet_id)

@poet_bp.route('/<int:poet_id>/books', methods=['GET'])
def get_poet_with_books(poet_id):
    return PoetController.get_with_books(poet_id)

@poet_bp.route('', methods=['POST'])
@auth_required
def create_poet():
    return PoetController.create()

@poet_bp.route('/<int:poet_id>', methods=['PUT'])
@auth_required
def update_poet(poet_id):
    return PoetController.update(poet_id)

@poet_bp.route('/<int:poet_id>', methods=['DELETE'])
@auth_required
def delete_poet(poet_id):
    return PoetController.delete(poet_id)
