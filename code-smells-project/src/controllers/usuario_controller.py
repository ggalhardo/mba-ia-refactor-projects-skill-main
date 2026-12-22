from flask import request, jsonify
from src.models import usuario_model

def listar_usuarios():
    try:
        usuarios = usuario_model.get_todos_usuarios()
        return jsonify({"dados": usuarios, "sucesso": True}), 200
    except Exception as e:
        return jsonify({"erro": str(e)}), 500

def buscar_usuario(id):
    try:
        usuario = usuario_model.get_usuario_por_id(id)
        if usuario:
            return jsonify({"dados": usuario, "sucesso": True}), 200
        else:
            return jsonify({"erro": "Usuário não encontrado"}), 404
    except Exception as e:
        return jsonify({"erro": str(e)}), 500

def criar_usuario():
    try:
        dados = request.get_json()
        if not dados or "nome" not in dados or "email" not in dados or "senha" not in dados:
            return jsonify({"erro": "Campos obrigatórios ausentes"}), 400

        id = usuario_model.criar_usuario(dados["nome"], dados["email"], dados["senha"], dados.get("tipo", "cliente"))
        return jsonify({"dados": {"id": id}, "sucesso": True, "mensagem": "Usuário criado"}), 201
    except Exception as e:
        return jsonify({"erro": str(e)}), 500

def login():
    try:
        dados = request.get_json()
        if not dados or "email" not in dados or "senha" not in dados:
            return jsonify({"erro": "Credenciais inválidas"}), 400

        usuario = usuario_model.login_usuario(dados["email"], dados["senha"])
        if usuario:
            return jsonify({"dados": usuario, "sucesso": True}), 200
        else:
            return jsonify({"erro": "E-mail ou senha inválidos", "sucesso": False}), 401
    except Exception as e:
        return jsonify({"erro": str(e)}), 500
