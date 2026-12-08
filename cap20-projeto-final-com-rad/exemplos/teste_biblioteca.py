# Python na prática — 20. Projeto final com RAD
# Seção 20.6

from datetime import date
import sqlite3

from banco_biblioteca import BancoBiblioteca

bd = BancoBiblioteca("teste_biblioteca.db")

# Cadastros
id_quinze = bd.incluir_livro("O Quinze", "Rachel de Queiroz", 1930)
id_iracema = bd.incluir_livro("Iracema", "José de Alencar", 1865)
id_marta = bd.incluir_leitor("Marta Souza", "85 99999-0001")
id_joao = bd.incluir_leitor("João Lima", "85 98888-0002")

try:
    bd.incluir_leitor("Outra pessoa", "85 99999-0001")
except sqlite3.IntegrityError:
    print("Telefone repetido foi recusado.")

# Empréstimos
bd.emprestar(id_quinze, id_marta, hoje=date(2026, 11, 20))
try:
    bd.emprestar(id_quinze, id_joao, hoje=date(2026, 11, 21))
except ValueError as erro:
    print("Segundo empréstimo recusado:", erro)

print("Disponíveis:", [livro["titulo"] for livro in bd.livros_disponiveis()])
for e in bd.emprestimos_abertos():
    print(f"Aberto: {e['titulo']} com {e['nome']}, prazo {e['prazo']}")

try:
    bd.excluir_livro(id_quinze)
except sqlite3.IntegrityError:
    print("Livro com empréstimo registrado não pode ser excluído.")

emprestimo = bd.emprestimos_abertos()[0]["id"]
print("Devolvido:", bd.devolver(emprestimo, hoje=date(2026, 12, 2)))
print("Devolvido de novo:", bd.devolver(emprestimo))
print("Abertos:", len(bd.emprestimos_abertos()))

bd.fechar()
