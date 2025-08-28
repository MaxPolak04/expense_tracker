from marshmallow import Schema, fields
from .user import UserSchema


class CategorySchema(Schema):
    id = fields.Int(dump_only=True)
    name = fields.Str(required=True)
    description = fields.Str(required=False, allow_none=True)
    is_default = fields.Bool(dump_only=True)
    user_id = fields.Int(dump_only=True)
    user = fields.Nested(UserSchema, dump_only=True)
    created_at = fields.DateTime(dump_only=True)
