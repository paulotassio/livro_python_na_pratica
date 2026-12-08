# Python na prática — 16. Python com banco de dados
# Seção 16.5
# Execute antes: exemplo_16_03_1.py e exemplo_16_04_1.py. Este exemplo usa arquivos ou tabelas criados antes.

import sqlite3

conexao = sqlite3.connect("loja.db")
cursor = conexao.cursor()

cursor.execute("SELECT id, nome, preco, estoque FROM produtos")
for id_, nome, preco, estoque in cursor.fetchall():
    print(f"{id_:2} {nome:<10} R$ {preco:7.2f} {estoque:5}")

conexao.close()
