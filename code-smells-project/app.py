from flask import Flask, jsonify
from flask_cors import CORS
from src.config.settings import Config
from src.views.routes import api_bp
from src.middlewares.error_handler import register_error_handlers
from database import get_db

app = Flask(__name__)
app.config.from_object(Config)
CORS(app)

# Registrar Error Handlers Globais
register_error_handlers(app)

# Registrar Blueprint de Rotas MVC
app.register_blueprint(api_bp)

@app.route("/")
def index():
    return jsonify({
        "mensagem": "Bem-vindo à API da Loja (Refatorada MVC)",
        "versao": "2.0.0",
        "endpoints": {
            "produtos": "/produtos",
            "usuarios": "/usuarios",
            "pedidos": "/pedidos",
            "login": "/login",
            "relatorios": "/relatorios/vendas",
            "health": "/health"
        }
    })

if __name__ == "__main__":
    get_db()
    print("=" * 50)
    print("SERVIDOR INICIADO (MVC COMPOSITION ROOT)")
    print(f"Rodando em http://localhost:5000 (Debug: {Config.DEBUG})")
    print("=" * 50)
    app.run(host="0.0.0.0", port=5000, debug=Config.DEBUG)
