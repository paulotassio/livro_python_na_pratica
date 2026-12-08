# Python na prática — 20. Projeto final com RAD
# Gabarito, Questão 1

from datetime import date
from banco_biblioteca import BancoBiblioteca

bd = BancoBiblioteca("teste_q1.db")
livro1 = bd.incluir_livro("Grande Sertão: Veredas", "Guimarães Rosa", 1956)
livro2 = bd.incluir_livro("Capitães da Areia", "Jorge Amado", 1937)
leitor = bd.incluir_leitor("Rute Alves", "85 97777-1000")

em_dia = bd.emprestar(livro1, leitor, hoje=date(2026, 12, 1))
atrasado = bd.emprestar(livro2, leitor, hoje=date(2026, 11, 1))

hoje = date(2026, 12, 7)
print("Novo prazo:", bd.renovar(em_dia, hoje).strftime("%d/%m/%Y"))
try:
    bd.renovar(atrasado, hoje)
except ValueError as erro:
    print("Recusado:", erro)
bd.fechar()
