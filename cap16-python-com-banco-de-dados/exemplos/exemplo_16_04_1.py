# Python na prática — 16. Python com banco de dados
# Seção 16.4
# Execute antes: exemplo_16_03_1.py. Este exemplo usa arquivos ou tabelas criados antes.

import sqlite3

conexao = sqlite3.connect("loja.db")
cursor = conexao.cursor()

cursor.execute(
    "INSERT INTO produtos (nome, preco, estoque) VALUES (?, ?, ?)",
    ("Caderno", 18.90, 40),
)
print("Id gerado:", cursor.lastrowid)

novos = [
    ("Caneta", 2.50, 100),
    ("Mochila", 129.90, 5),
    ("Régua", 4.00, 0),
    ("Lápis", 1.20, 250),
]
cursor.executemany(
    "INSERT INTO produtos (nome, preco, estoque) VALUES (?, ?, ?)", novos
)

conexao.commit()
print(cursor.rowcount, "produtos incluídos de uma vez.")
conexao.close()
