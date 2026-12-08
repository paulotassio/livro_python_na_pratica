# Python na prática — 20. Projeto final com RAD
# Gabarito, Questão 2

from datetime import date
from banco_biblioteca import BancoBiblioteca

bd = BancoBiblioteca("teste_q2.db")
leitor = bd.incluir_leitor("Rute Alves", "85 97777-1000")
for i in range(1, 5):
    livro = bd.incluir_livro(f"Livro {i}", "Autor", None)
    try:
        bd.emprestar(livro, leitor, hoje=date(2026, 12, 7))
        print(f"Livro {i}: emprestado")
    except ValueError as erro:
        print(f"Livro {i}: {erro}")
bd.fechar()
