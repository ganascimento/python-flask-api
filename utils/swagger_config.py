swagger_template = {
    "swagger": "2.0",
    "info": {
        "title": "Minha API com JWT",
        "description": "Exemplo de API protegida com JWT usando Flasgger",
        "version": "1.0"
    },
    "securityDefinitions": {
        "Bearer": {
            "type": "apiKey",
            "name": "Authorization",
            "in": "header",
            "description": "Adicione 'Bearer <token>' no campo"
        }
    },
    "security": [{"Bearer": []}]
}