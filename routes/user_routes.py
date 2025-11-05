from flask import Blueprint
from controllers.user_controller import UserController
from middlewares import auth_required

user_bp = Blueprint('users', __name__)

@user_bp.route('', methods=['GET'])
@auth_required
def get_all_users():
    return UserController.get_all()

@user_bp.route('/<int:user_id>', methods=['GET'])
@auth_required
def get_user_by_id(user_id):
    return UserController.get_by_id(user_id)

@user_bp.route('/<int:user_id>', methods=['PUT'])
@auth_required
def update_user(user_id):
    return UserController.update(user_id)

@user_bp.route('/<int:user_id>', methods=['DELETE'])
@auth_required
def delete_user(user_id):
    return UserController.delete(user_id)
