from marshmallow import Schema, fields, validate

class CreateUserSchema(Schema):
    name = fields.Str(required=True, validate=validate.Length(min=5, max=80))
    username = fields.Str(required=True, validate=validate.Length(min=6, max=50))
    password = fields.Str(required=True, validate=validate.Length(min=8, max=50))
    learning_language = fields.Str(required=True, validate=validate.Length(equal=5))
    native_language = fields.Str(required=True, validate=validate.Length(equal=5))
    level = fields.Str(required=True, validate=validate.Length(equal=2))

class UpdateUserSchema(Schema):
    name = fields.Str(required=True, validate=validate.Length(min=5, max=80))
    learning_language = fields.Str(required=True, validate=validate.Length(equal=5))
    native_language = fields.Str(required=True, validate=validate.Length(equal=5))
    level = fields.Str(required=True, validate=validate.Length(equal=2))

class ChangeUserPasswordSchema(Schema):
    currentPassword = fields.Str(required=True, validate=validate.Length(min=8, max=50))
    newPassword = fields.Str(required=True, validate=validate.Length(min=8, max=50))