from marshmallow import Schema, fields
from marshmallow_enum import EnumField
from app.models.transaction import TransactionType
from .category import CategorySchema


class TransactionSchema(Schema):
    id = fields.Int(dump_only=True)
    amount = fields.Decimal(as_string=True, required=True)
    description = fields.Str(required=True)
    transaction_date = fields.Date(required=True)
    transaction_type = EnumField(TransactionType, by_value=True, required=True)
    category_id = fields.Int(required=True)
    category = fields.Nested(CategorySchema, dump_only=True)
    user_id = fields.Int(dump_only=True)
    created_at = fields.DateTime(dump_only=True)
    updated_at = fields.DateTime(dump_only=True)

