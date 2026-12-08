# Python na prática — 20. Projeto final com RAD
# Gabarito, Questão 4

from datetime import date
from banco_biblioteca import BancoBiblioteca

bd = BancoBiblioteca("teste_q4.db")
leitor = bd.incluir_leitor("Rute Alves", "85 97777-1000")
livros = {titulo: bd.incluir_livro(titulo, "Autor", None)
          for titulo in ["Iracema", "O Quinze", "Vidas Secas"]}

# Simula vários empréstimos e devoluções
for titulo, vezes in [("O Quinze", 3), ("Iracema", 1), ("Vidas Secas", 2)]:
    for _ in range(vezes):
        id_emp = bd.emprestar(livros[titulo], leitor, hoje=date(2026, 9, 1))
        bd.devolver(id_emp, hoje=date(2026, 9, 10))

for posicao, linha in enumerate(bd.mais_emprestados(), start=1):
    print(f"{posicao}º {linha['titulo']} — {linha['vezes']} empréstimo(s)")
bd.fechar()
