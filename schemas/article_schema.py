from marshmallow import Schema, fields, validate

class ArticleSchema(Schema):
    theme = fields.Str(required=True, validate=validate.Length(min=4, max=20))