# Python na prática — 20. Projeto final com RAD
# Gabarito, Questão 5

import csv
from datetime import date
from banco_biblioteca import BancoBiblioteca


def exportar_atrasados(bd, arquivo, hoje):
    registros = bd.atrasados(hoje)
    with open(arquivo, "w", encoding="utf-8-sig", newline="") as f:
        escritor = csv.writer(f, delimiter=";")
        escritor.writerow(["livro", "leitor", "telefone", "prazo", "dias_atraso"])
        for r in registros:
            prazo = date.fromisoformat(r["prazo"])
            escritor.writerow([r["titulo"], r["nome"], r["telefone"],
                               prazo.strftime("%d/%m/%Y"), (hoje - prazo).days])
    return len(registros)


bd = BancoBiblioteca("teste_q5.db")
marta = bd.incluir_leitor("Marta Souza", "85 99999-0001")
joao = bd.incluir_leitor("João Lima", "85 98888-0002")
l1 = bd.incluir_livro("O Quinze", "Rachel de Queiroz", 1930)
l2 = bd.incluir_livro("Iracema", "José de Alencar", 1865)
l3 = bd.incluir_livro("Vidas Secas", "Graciliano Ramos", 1938)

bd.emprestar(l1, marta, hoje=date(2026, 11, 2))
bd.emprestar(l2, joao, hoje=date(2026, 11, 15))
bd.emprestar(l3, joao, hoje=date(2026, 12, 1))     # ainda no prazo

total = exportar_atrasados(bd, "atrasados.csv", hoje=date(2026, 12, 7))
print(f"{total} empréstimo(s) em atraso exportado(s).")
with open("atrasados.csv", encoding="utf-8-sig") as f:
    print(f.read(), end="")
bd.fechar()
