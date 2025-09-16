from flask import Blueprint, request, jsonify
from utils.auth_utils import token_required
from schemas.article_schema import ArticleSchema
from services.article_service import ArticleService
from utils.user_identity import get_user_id

article_bp = Blueprint('article', __name__)
article_service = ArticleService()

@article_bp.route('/article', methods=['POST'])
@token_required
def generate():
    """
    Generate article for reading practice
    ---
    security:
      - Bearer: []
    tags:
      - Article
    parameters:
      - name: body
        in: body
        required: true
        schema:
          type: object
          properties:
            theme:
              type: string
              description: Article theme
    responses:
      200:
        description: Article generated successfully
        schema:
          type: object
          properties:
            result:
              type: string
      400:
        description: Error generating article
    """
    user_id = get_user_id(request)
    data = request.get_json()
    schema = ArticleSchema()
    errors = schema.validate(data)
    if errors:
        return jsonify(errors), 400
    
    try:
        result = article_service.generate_article(user_id, data['theme'])

        return jsonify(result)
    except Exception as e:
        return jsonify({'error': str(e)}), 400