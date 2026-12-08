# Python na prática — 16. Python com banco de dados
# Seção 16.6
# Execute antes: os exemplos 16_03 a 16_05. Este exemplo usa arquivos ou tabelas criados antes.

import sqlite3

conexao = sqlite3.connect("loja.db")
cursor = conexao.cursor()

# Altera o preço e o estoque de um produto
cursor.execute("UPDATE produtos SET preco = ?, estoque = ? WHERE id = ?",
               (21.50, 35, 1))
print("Alterados:", cursor.rowcount)

# Reajusta em 10% todos os produtos com preço abaixo de R$ 5,00
cursor.execute("UPDATE produtos SET preco = ROUND(preco * 1.10, 2) WHERE preco < 5")
print("Reajustados:", cursor.rowcount)

# Exclui os produtos sem estoque
cursor.execute("DELETE FROM produtos WHERE estoque = 0")
print("Excluídos:", cursor.rowcount)

# Tentativa de excluir um id que não existe
cursor.execute("DELETE FROM produtos WHERE id = ?", (99,))
print("Excluídos:", cursor.rowcount)

conexao.commit()

cursor.execute("SELECT id, nome, preco, estoque FROM produtos")
for registro in cursor:
    print(registro)

conexao.close()
