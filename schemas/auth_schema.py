from marshmallow import Schema, fields, validate

class AuthSchema(Schema):
    username = fields.Str(required=True, validate=validate.Length(min=6, max=50))
    password = fields.Str(required=True, validate=validate.Length(min=8, max=50))