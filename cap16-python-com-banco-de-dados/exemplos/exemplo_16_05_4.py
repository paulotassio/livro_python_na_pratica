# Python na prática — 16. Python com banco de dados
# Seção 16.5
# Execute antes: exemplo_16_03_1.py e exemplo_16_04_1.py. Este exemplo usa arquivos ou tabelas criados antes.

import sqlite3

conexao = sqlite3.connect("loja.db")
conexao.row_factory = sqlite3.Row
cursor = conexao.cursor()

cursor.execute("SELECT * FROM produtos WHERE preco < ?", (5,))
for produto in cursor:
    print(f"{produto['nome']}: R$ {produto['preco']:.2f}")

conexao.close()
