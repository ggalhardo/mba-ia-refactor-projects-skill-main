from flask import jsonify
from sqlalchemy.exc import SQLAlchemyError

def register_error_handlers(app):
    @app.errorhandler(404)
    def not_found(e):
        return jsonify({"error": "Recurso não encontrado", "success": False}), 404

    @app.errorhandler(500)
    def internal_error(e):
        return jsonify({"error": "Erro interno do servidor", "success": False}), 500

    @app.errorhandler(Exception)
    def handle_exception(e):
        return jsonify({"error": str(e), "success": False}), 500
