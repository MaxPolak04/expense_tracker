from flask import Blueprint


def register_blueprints(app):
    """Registers all blueprints with prefixes"""
    
    from .categories import categories_bp
    from .transactions import transactions_bp
    
    app.register_blueprint(categories_bp, url_prefix='/api/v1')
    app.register_blueprint(transactions_bp, url_prefix='/api/v1')