from flask import request, jsonify
from src.models import produto_model

def listar_produtos():
    try:
        produtos = produto_model.get_todos_produtos()
        return jsonify({"dados": produtos, "sucesso": True}), 200
    except Exception as e:
        return jsonify({"erro": str(e)}), 500

def buscar_produto(id):
    try:
        produto = produto_model.get_produto_por_id(id)
        if produto:
            return jsonify({"dados": produto, "sucesso": True}), 200
        else:
            return jsonify({"erro": "Produto não encontrado", "sucesso": False}), 404
    except Exception as e:
        return jsonify({"erro": str(e)}), 500

def criar_produto():
    try:
        dados = request.get_json()
        if not dados:
            return jsonify({"erro": "Dados inválidos"}), 400
        if "nome" not in dados or "preco" not in dados or "estoque" not in dados:
            return jsonify({"erro": "Campos obrigatórios ausentes"}), 400

        nome = dados["nome"]
        descricao = dados.get("descricao", "")
        preco = float(dados["preco"])
        estoque = int(dados["estoque"])
        categoria = dados.get("categoria", "geral")

        if preco < 0 or estoque < 0:
            return jsonify({"erro": "Preço e estoque não podem ser negativos"}), 400

        id = produto_model.criar_produto(nome, descricao, preco, estoque, categoria)
        return jsonify({"dados": {"id": id}, "sucesso": True, "mensagem": "Produto criado"}), 201
    except Exception as e:
        return jsonify({"erro": str(e)}), 500

def atualizar_produto(id):
    try:
        dados = request.get_json()
        produto = produto_model.get_produto_por_id(id)
        if not produto:
            return jsonify({"erro": "Produto não encontrado"}), 404

        nome = dados.get("nome", produto["nome"])
        descricao = dados.get("descricao", produto["descricao"])
        preco = float(dados.get("preco", produto["preco"]))
        estoque = int(dados.get("estoque", produto["estoque"]))
        categoria = dados.get("categoria", produto["categoria"])

        produto_model.atualizar_produto(id, nome, descricao, preco, estoque, categoria)
        return jsonify({"sucesso": True, "mensagem": "Produto atualizado"}), 200
    except Exception as e:
        return jsonify({"erro": str(e)}), 500

def deletar_produto(id):
    try:
        produto = produto_model.get_produto_por_id(id)
        if not produto:
            return jsonify({"erro": "Produto não encontrado"}), 404
        produto_model.deletar_produto(id)
        return jsonify({"sucesso": True, "mensagem": "Produto deletado"}), 200
    except Exception as e:
        return jsonify({"erro": str(e)}), 500

def buscar_produtos():
    try:
        termo = request.args.get("q", "")
        categoria = request.args.get("categoria", None)
        preco_min = request.args.get("preco_min", None)
        preco_max = request.args.get("preco_max", None)

        if preco_min:
            preco_min = float(preco_min)
        if preco_max:
            preco_max = float(preco_max)

        resultados = produto_model.buscar_produtos(termo, categoria, preco_min, preco_max)
        return jsonify({"dados": resultados, "total": len(resultados), "sucesso": True}), 200
    except Exception as e:
        return jsonify({"erro": str(e)}), 500
