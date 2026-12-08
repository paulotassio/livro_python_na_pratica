# Python na prática — 16. Python com banco de dados
# Gabarito, Questão 2
# Execute antes: questao_1.py. Este exemplo usa arquivos ou tabelas criados antes.
# Valores digitados no exemplo do livro: 'ca'

import sqlite3

conexao = sqlite3.connect("escola.db")

print("Aprovados:")
for nome, nota in conexao.execute(
        "SELECT nome, nota FROM alunos WHERE nota >= 7 ORDER BY nota DESC"):
    print(f"  {nome}: {nota}")

quantidade, media = conexao.execute(
    "SELECT COUNT(*), AVG(nota) FROM alunos").fetchone()
print(f"{quantidade} alunos, média geral {media:.2f}")

trecho = input("Buscar nome que contém: ")
encontrados = conexao.execute(
    "SELECT nome FROM alunos WHERE nome LIKE ? ORDER BY nome", (f"%{trecho}%",)
).fetchall()
print("Encontrados:", [linha[0] for linha in encontrados])

conexao.close()
