# Python na prática — 16. Python com banco de dados
# Seção 16.7
# Execute antes: os exemplos 16_03 a 16_06. Este exemplo usa arquivos ou tabelas criados antes.

import sqlite3

conexao = sqlite3.connect("loja.db")

for nome, preco in [("Borracha", 1.50), ("Caneta", 3.00), ("Cola", -2.00)]:
    try:
        with conexao:
            conexao.execute("INSERT INTO produtos (nome, preco) VALUES (?, ?)",
                            (nome, preco))
        print(f"{nome}: incluído.")
    except sqlite3.IntegrityError as e:
        print(f"{nome}: recusado ({e}).")

conexao.close()
