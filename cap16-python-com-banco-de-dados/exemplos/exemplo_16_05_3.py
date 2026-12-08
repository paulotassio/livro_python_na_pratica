# Python na prática — 16. Python com banco de dados
# Seção 16.5
# Execute antes: exemplo_16_03_1.py e exemplo_16_04_1.py. Este exemplo usa arquivos ou tabelas criados antes.

import sqlite3

conexao = sqlite3.connect("loja.db")
cursor = conexao.cursor()

cursor.execute("""
    SELECT COUNT(*), SUM(estoque), AVG(preco), MAX(preco), SUM(preco * estoque)
    FROM produtos
""")
qtd, unidades, media, maior, valor_total = cursor.fetchone()
print(f"{qtd} produtos, {unidades} unidades em estoque")
print(f"Preço médio: R$ {media:.2f} | Maior preço: R$ {maior:.2f}")
print(f"Valor total do estoque: R$ {valor_total:.2f}")

conexao.close()
