from flask import Blueprint


categories_bp = Blueprint('categories', __name__)


@categories_bp.route('/categories', methods=['GET'])
def get_categories():
    pass


@categories_bp.route('/categories/<int:category_id>', methods=['GET'])
def get_single_category(category_id):
    pass


@categories_bp.route('/categories', methods=['POST'])
def create_category():
    pass


@categories_bp.route('/categories', methods=['PUT'])
def update_category():
    pass


@categories_bp.route('/categories/<int:category_id>', methods=['DELETE'])
def delete_category(category_id):
    pass
