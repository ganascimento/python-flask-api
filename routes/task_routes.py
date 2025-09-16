from flask import Blueprint, request, jsonify
from services.task_service import TaskService
from utils.auth_utils import token_required
from utils.user_identity import get_user_id

task_bp = Blueprint('task', __name__)
task_service = TaskService()

@task_bp.route('/task/user', methods=['GET'])
@token_required
def login():
    """
    Get tasks by user
    ---
    security:
      - Bearer: []
    tags:
      - Task
    responses:
      200:
        description: Successfully
        schema:
          type: object
          properties:
            result:
              type: string
      400:
        description: Error
    """

    try:
        user_id = get_user_id(request)
        result = task_service.get_by_user(user_id)
        return jsonify(result)
    except Exception as e:
        return jsonify({'error': str(e)}), 400

@task_bp.route('/task/exists', methods=['GET'])
@token_required
def exists():
    try:
        user_id = get_user_id(request)
        result = task_service.exists(user_id)
        return jsonify(result)
    except Exception as e:
        return jsonify({'error': str(e)}), 400

@task_bp.route('/task', methods=['POST'])
@token_required
def create():
    try:
        user_id = get_user_id(request)
        task_service.create(user_id)
    except Exception as e:
        return jsonify({'error': str(e)}), 400