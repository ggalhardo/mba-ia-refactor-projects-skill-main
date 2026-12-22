from flask import Blueprint, jsonify, request
from src.controllers import produto_controller, usuario_controller, pedido_controller
from database import get_db

api_bp = Blueprint("api", __name__)

@api_bp.route("/produtos", methods=["GET"])
def listar_produtos():
    return produto_controller.listar_produtos()

@api_bp.route("/produtos/busca", methods=["GET"])
def buscar_produtos():
    return produto_controller.buscar_produtos()

@api_bp.route("/produtos/<int:id>", methods=["GET"])
def buscar_produto(id):
    return produto_controller.buscar_produto(id)

@api_bp.route("/produtos", methods=["POST"])
def criar_produto():
    return produto_controller.criar_produto()

@api_bp.route("/produtos/<int:id>", methods=["PUT"])
def atualizar_produto(id):
    return produto_controller.atualizar_produto(id)

@api_bp.route("/produtos/<int:id>", methods=["DELETE"])
def deletar_produto(id):
    return produto_controller.deletar_produto(id)

@api_bp.route("/usuarios", methods=["GET"])
def listar_usuarios():
    return usuario_controller.listar_usuarios()

@api_bp.route("/usuarios/<int:id>", methods=["buscar_usuario"])
def buscar_usuario(id):
    return usuario_controller.buscar_usuario(id)

@api_bp.route("/usuarios", methods=["POST"])
def criar_usuario():
    return usuario_controller.criar_usuario()

@api_bp.route("/login", methods=["POST"])
def login():
    return usuario_controller.login()

@api_bp.route("/pedidos", methods=["POST"])
def criar_pedido():
    return pedido_controller.criar_pedido()

@api_bp.route("/pedidos", methods=["GET"])
def listar_todos_pedidos():
    return pedido_controller.listar_todos_pedidos()

@api_bp.route("/pedidos/usuario/<int:usuario_id>", methods=["GET"])
def listar_pedidos_usuario(usuario_id):
    return pedido_controller.listar_pedidos_usuario(usuario_id)

@api_bp.route("/pedidos/<int:pedido_id>/status", methods=["PUT"])
def atualizar_status_pedido(pedido_id):
    return pedido_controller.atualizar_status_pedido(pedido_id)

@api_bp.route("/relatorios/vendas", methods=["GET"])
def relatorio_vendas():
    return pedido_controller.relatorio_vendas()

@api_bp.route("/health", methods=["GET"])
def health_check():
    return jsonify({"status": "ok", "versao": "2.0.0 MVC"}), 200
