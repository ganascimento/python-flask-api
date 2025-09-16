from flask import Blueprint, request, jsonify
from schemas.auth_schema import AuthSchema
from services.auth_service import AuthService

auth_bp = Blueprint('auth', __name__)
auth_service = AuthService()

@auth_bp.route('/login', methods=['POST'])
def login():
    """
    User authentication
    ---
    tags:
      - Authentication
    parameters:
      - name: body
        in: body
        required: true
        schema:
          type: object
          properties:
            username:
              type: string
            password:
              type: string
    responses:
      200:
        description: Token generated
        schema:
          type: object
          properties:
            token:
              type: string
      401:
        description: Invalid credentials
    """
    
    data = request.get_json()
    schema = AuthSchema()
    errors = schema.validate(data)
    if errors:
        return jsonify(errors), 400
    
    try:
        token = auth_service.authenticate(data['username'], data['password'])
        return jsonify({'token': token})
    except Exception as e:
        return jsonify({'error': str(e)}), 400