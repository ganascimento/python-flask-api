from flask import Blueprint, request, jsonify
from utils.auth_utils import token_required
from services.user_service import UserService
from schemas.user_schema import ChangeUserPasswordSchema, CreateUserSchema, UpdateUserSchema
from utils.user_identity import get_user_id

user_bp = Blueprint('user', __name__)
user_service = UserService()

@user_bp.route('/users', methods=['POST'])
def create_user():
    """
    Create new user
    ---
    tags:
      - Usuário
    parameters:
      - name: body
        in: body
        required: true
        schema:
          type: object
          properties:
            name:
              type: string
            username:
              type: string
            password:
              type: string
            learning_language:
              type: string
            native_language:
              type: string
            level:
              type: string
    responses:
      200:
        description: User created
    """

    data = request.get_json()
    schema = CreateUserSchema()
    errors = schema.validate(data)
    if errors:
        return jsonify(errors), 400
    
    user, token = user_service.create(
        data['name'],
        data['username'],
        data['password'],
        data['learning_language'],
        data['native_language'],
        data['level']
    )

    return jsonify({
        'message': 'User created!',
        'user_id': user.id,
        'token': token
    })

@user_bp.route('/users', methods=['PUT'])
@token_required
def update_user():
    """
    Update user data
    ---
    security:
      - Bearer: []
    tags:
      - Usuário
    parameters:
      - name: body
        in: body
        required: true
        schema:
          type: object
          properties:
            name:
              type: string
            learning_language:
              type: string
            native_language:
              type: string
            level:
              type: string
    responses:
      200:
        description: User changed successfully!
      401:
        description: Not authorized!
    """

    user_id = get_user_id(request)
    data = request.get_json()
    schema = UpdateUserSchema()
    errors = schema.validate(data)
    if errors:
        return jsonify(errors), 400

    user = user_service.update(
      user_id,
      data["name"],
      data["learning_language"],
      data["native_language"],
      data["level"]
    )
    
    if not user:
        return jsonify({'message': 'Usuário não encontrado!'}), 404
    return jsonify({'message': 'User changed successfully!'})

@user_bp.route('/users', methods=['GET'])
@token_required
def get_user():
    """
    Get user data
    ---
    security:
      - Bearer: []
    tags:
      - Usuário
    responses:
      200:
        description: User data returned successfully!
      401:
        description: Not authorized!
      404:
        description: Usuário não encontrado!
    """
    user_id = get_user_id(request)
    user = user_service.get(user_id)
    if not user:
        return jsonify({'message': 'Usuário não encontrado!'}), 404
    return jsonify(user)

@user_bp.route('/users/change-password', methods=['PUT'])
@token_required
def change_password_user():
    """
    Change user password
    ---
    security:
      - Bearer: []
    tags:
      - Usuário
    parameters:
      - name: body
        in: body
        required: true
        schema:
          type: object
          properties:
            currentPassword:
              type: string
            newPassword:
              type: string
    responses:
      200:
        description: Password changed successfully!
      400:
        description: Validation error
      401:
        description: Not authorized!
    """
    user_id = get_user_id(request)
    data = request.get_json()
    schema = ChangeUserPasswordSchema()
    errors = schema.validate(data)
    if errors:
        return jsonify(errors), 400

    user_service.change_password(
      user_id,
      data["currentPassword"],
      data["newPassword"],
    )
    return jsonify({'message': 'Password changed successfully!'})