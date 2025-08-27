from flask import Blueprint


transactions_bp = Blueprint('transactions', __name__)


@transactions_bp.route('/transactions', methods=['GET'])
def get_transactions():
    pass


@transactions_bp.route('/transactions/<int:trnsaction_id>', methods=['GET'])
def get_single_transaction(transaction_id):
    pass


@transactions_bp.route('/transactions', methods=['POST'])
def add_transaction():
    pass


@transactions_bp.route('/transactions/<int:transaction_id>', methods=['PUT'])
def update_transaction(transaction_id):
    pass


@transactions_bp.route('/transactions/<int:transaction_id>', methods=['DELETE'])
def delete_transaction(transaction_id):
    pass
