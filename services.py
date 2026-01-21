from db import get_connection

def criar_despesa(dados):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO despesas (descricao, valor, data) VALUES (?, ?, ?)",
        (dados["descricao"], dados["valor"], dados["data"])
    )

    conn.commit()
    novo_id = cursor.lastrowid
    conn.close()

    return {
        "id": novo_id,
        "descricao": dados["descricao"],
        "valor": dados["valor"],
        "data": dados["data"],
    }


def listar_despesas():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT id, descricao, valor, data FROM despesas ORDER BY id ASC")
    rows = cursor.fetchall()
    conn.close()

    return [dict(row) for row in rows]


def buscar_despesa_por_id(id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT id, descricao, valor, data FROM despesas WHERE id = ?",
        (id,)
    )
    row = cursor.fetchone()
    conn.close()

    return dict(row) if row else None
