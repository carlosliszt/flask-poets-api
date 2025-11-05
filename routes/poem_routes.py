from flask import Blueprint
from controllers.poem_controller import PoemController
from middlewares import auth_required

poem_bp = Blueprint('poems', __name__)

@poem_bp.route('', methods=['GET'])
def get_all_poems():
    return PoemController.get_all()

@poem_bp.route('/<int:poem_id>', methods=['GET'])
def get_poem_by_id(poem_id):
    return PoemController.get_by_id(poem_id)

@poem_bp.route('', methods=['POST'])
@auth_required
def create_poem():
    return PoemController.create()

@poem_bp.route('/<int:poem_id>', methods=['PUT'])
@auth_required
def update_poem(poem_id):
    return PoemController.update(poem_id)

@poem_bp.route('/<int:poem_id>', methods=['DELETE'])
@auth_required
def delete_poem(poem_id):
    return PoemController.delete(poem_id)
