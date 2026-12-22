from database import get_db

def criar_pedido(usuario_id, status, total):
    db = get_db()
    cursor = db.cursor()
    cursor.execute(
        "INSERT INTO pedidos (usuario_id, status, total) VALUES (?, ?, ?)",
        (usuario_id, status, total)
    )
    db.commit()
    return cursor.lastrowid

def adicionar_item_pedido(pedido_id, produto_id, quantidade, preco_unitario):
    db = get_db()
    cursor = db.cursor()
    cursor.execute(
        "INSERT INTO itens_pedido (pedido_id, produto_id, quantidade, preco_unitario) VALUES (?, ?, ?, ?)",
        (pedido_id, produto_id, quantidade, preco_unitario)
    )
    db.commit()
    return cursor.lastrowid

def atualizar_estoque(produto_id, novo_estoque):
    db = get_db()
    cursor = db.cursor()
    cursor.execute(
        "UPDATE produtos SET estoque = ? WHERE id = ?",
        (novo_estoque, produto_id)
    )
    db.commit()

def get_todos_pedidos():
    db = get_db()
    cursor = db.cursor()
    cursor.execute("SELECT * FROM pedidos")
    return [dict(row) for row in cursor.fetchall()]

def get_pedidos_por_usuario(usuario_id):
    db = get_db()
    cursor = db.cursor()
    cursor.execute("SELECT * FROM pedidos WHERE usuario_id = ?", (usuario_id,))
    return [dict(row) for row in cursor.fetchall()]

def atualizar_status_pedido(pedido_id, status):
    db = get_db()
    cursor = db.cursor()
    cursor.execute("UPDATE pedidos SET status = ? WHERE id = ?", (status, pedido_id))
    db.commit()
    return True
