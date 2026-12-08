# Python na prática — 16. Python com banco de dados
# Seção 16.5
# Execute antes: exemplo_16_03_1.py e exemplo_16_04_1.py. Este exemplo usa arquivos ou tabelas criados antes.

import sqlite3

conexao = sqlite3.connect("loja.db")
cursor = conexao.cursor()

cursor.execute("SELECT nome, preco FROM produtos ORDER BY preco DESC LIMIT 3")
print("Três mais caros:", cursor.fetchall())

cursor.execute("SELECT nome FROM produtos WHERE estoque = 0")
print("Sem estoque:", cursor.fetchall())

trecho = "ca"
cursor.execute("SELECT nome FROM produtos WHERE nome LIKE ? ORDER BY nome",
               (f"%{trecho}%",))
print("Contêm 'ca':", [linha[0] for linha in cursor.fetchall()])

cursor.execute("SELECT nome, preco FROM produtos WHERE id = ?", (3,))
produto = cursor.fetchone()
print("Produto 3:", produto)

cursor.execute("SELECT nome FROM produtos WHERE id = ?", (99,))
print("Produto 99:", cursor.fetchone())

conexao.close()
