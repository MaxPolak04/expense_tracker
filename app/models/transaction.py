from app import db
import enum


class TransactionType(enum.Enum):
    income = 'income'
    expense = 'expense'


class Transaction(db.Model):
    __tablename__ = 'transactions'

    id = db.Column(db.Integer, primary_key=True)
    amount = db.Column(db.Numeric(10, 2), nullable=False)
    description = db.Column(db.String(200), nullable=False)
    transaction_date = db.Column(db.Date, nullable=False)
    transaction_type = db.Column(db.Enum(TransactionType), default=TransactionType.expense, nullable=False)
    category_id = db.Column(db.Integer, db.ForeignKey('category.id'))
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'))
    created_at = db.Column(db.DateTime, server_default=db.func.now())
    updated_at = db.Column(db.DateTime, server_default=db.func.now(), onupdate=db.func.now())
    category = db.relationship('Category')
    user = db.relationship('User')

    def __repr__(self):
        return f'<Transaction {self.transaction_type.value} on {self.transaction_date}>'
