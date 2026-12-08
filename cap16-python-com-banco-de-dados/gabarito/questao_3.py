# Python na prática — 16. Python com banco de dados
# Gabarito, Questão 3
# Execute antes: questao_1.py. Este exemplo usa arquivos ou tabelas criados antes.
# Valores digitados no exemplo do livro: '5', '6.5'

import sqlite3

conexao = sqlite3.connect("escola.db")

try:
    id_aluno = int(input("Id do aluno: "))
    nova_nota = float(input("Nova nota: "))
    with conexao:
        cursor = conexao.execute("UPDATE alunos SET nota = ? WHERE id = ?",
                                 (nova_nota, id_aluno))
    if cursor.rowcount:
        print("Nota atualizada.")
    else:
        print("Aluno não encontrado.")
except ValueError:
    print("Valor inválido.")
except sqlite3.IntegrityError:
    print("A nota deve estar entre 0 e 10.")

with conexao:
    cursor = conexao.execute("DELETE FROM alunos WHERE nota < 3")
print(f"Alunos excluídos: {cursor.rowcount}")

conexao.close()
