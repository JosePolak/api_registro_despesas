from db import get_connection

def init_db():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS despesas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            descricao TEXT NOT NULL,
            valor REAL NOT NULL,
            data TEXT NOT NULL
        );
    ''')

    conn.commit()
    conn.close()
    print("Banco inicializado (tabela despesas pronta).")

if __name__ == "__main__":
    init_db()
