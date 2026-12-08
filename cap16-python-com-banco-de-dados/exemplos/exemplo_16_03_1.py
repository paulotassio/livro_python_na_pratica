# Python na prática — 16. Python com banco de dados
# Seção 16.3

import sqlite3

conexao = sqlite3.connect("loja.db")
cursor = conexao.cursor()

cursor.execute("""
    CREATE TABLE IF NOT EXISTS produtos (
        id      INTEGER PRIMARY KEY AUTOINCREMENT,
        nome    TEXT    NOT NULL UNIQUE,
        preco   REAL    NOT NULL CHECK (preco >= 0),
        estoque INTEGER NOT NULL DEFAULT 0
    )
""")

conexao.commit()
conexao.close()
print("Tabela criada.")
