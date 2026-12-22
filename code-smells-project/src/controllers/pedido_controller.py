from flask import request, jsonify
from src.models import pedido_model, produto_model, usuario_model

def criar_pedido():
    try:
        dados = request.get_json()
        if not dados or "usuario_id" not in dados or "itens" not in dados:
            return jsonify({"erro": "Dados do pedido inválidos"}), 400

        usuario_id = dados["usuario_id"]
        usuario = usuario_model.get_usuario_por_id(usuario_id)
        if not usuario:
            return jsonify({"erro": "Usuário não encontrado"}), 404

        itens = dados["itens"]
        total = 0
        itens_validados = []

        for item in itens:
            produto = produto_model.get_produto_por_id(item["produto_id"])
            if not produto:
                return jsonify({"erro": f"Produto {item['produto_id']} não encontrado"}), 404
            if produto["estoque"] < item["quantidade"]:
                return jsonify({"erro": f"Estoque insuficiente para {produto['nome']}"}), 400
            
            subtotal = produto["preco"] * item["quantidade"]
            total += subtotal
            itens_validados.append({
                "produto_id": produto["id"],
                "quantidade": item["quantidade"],
                "preco_unitario": produto["preco"],
                "novo_estoque": produto["estoque"] - item["quantidade"]
            })

        pedido_id = pedido_model.criar_pedido(usuario_id, "pendente", total)
        for item in itens_validados:
            pedido_model.adicionar_item_pedido(pedido_id, item["produto_id"], item["quantidade"], item["preco_unitario"])
            pedido_model.atualizar_estoque(item["produto_id"], item["novo_estoque"])

        return jsonify({"dados": {"pedido_id": pedido_id, "total": total}, "sucesso": True, "mensagem": "Pedido criado"}), 201
    except Exception as e:
        return jsonify({"erro": str(e)}), 500

def listar_todos_pedidos():
    try:
        pedidos = pedido_model.get_todos_pedidos()
        return jsonify({"dados": pedidos, "sucesso": True}), 200
    except Exception as e:
        return jsonify({"erro": str(e)}), 500

def listar_pedidos_usuario(usuario_id):
    try:
        pedidos = pedido_model.get_pedidos_por_usuario(usuario_id)
        return jsonify({"dados": pedidos, "sucesso": True}), 200
    except Exception as e:
        return jsonify({"erro": str(e)}), 500

def atualizar_status_pedido(pedido_id):
    try:
        dados = request.get_json()
        status = dados.get("status") if dados else None
        if not status:
            return jsonify({"erro": "Status obrigatório"}), 400

        pedido_model.atualizar_status_pedido(pedido_id, status)
        return jsonify({"sucesso": True, "mensagem": "Status atualizado"}), 200
    except Exception as e:
        return jsonify({"erro": str(e)}), 500

def relatorio_vendas():
    try:
        pedidos = pedido_model.get_todos_pedidos()
        total_vendas = sum(p["total"] for p in pedidos)
        return jsonify({"dados": {"total_pedidos": len(pedidos), "faturamento_total": total_vendas}, "sucesso": True}), 200
    except Exception as e:
        return jsonify({"erro": str(e)}), 500
