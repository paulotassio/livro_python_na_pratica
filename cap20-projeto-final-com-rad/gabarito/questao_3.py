# Python na prática — 20. Projeto final com RAD
# Gabarito, Questão 3

from datetime import date
from banco_biblioteca import BancoBiblioteca


def data_br(texto_iso):
    return date.fromisoformat(texto_iso).strftime("%d/%m/%Y")


def mostrar_historico(bd, id_leitor):
    leitor = bd.buscar_leitor(id_leitor)
    print(f"Histórico de {leitor['nome']}")
    print(f"{'Livro':<22}{'Saída':<12}{'Prazo':<12}Devolução")
    for h in bd.historico_leitor(id_leitor):
        devolucao = data_br(h["devolucao"]) if h["devolucao"] else "em aberto"
        print(f"{h['titulo']:<22}{data_br(h['data_saida']):<12}"
              f"{data_br(h['prazo']):<12}{devolucao}")


bd = BancoBiblioteca("teste_q3.db")
leitor = bd.incluir_leitor("Rute Alves", "85 97777-1000")
l1 = bd.incluir_livro("O Quinze", "Rachel de Queiroz", 1930)
l2 = bd.incluir_livro("Iracema", "José de Alencar", 1865)

e1 = bd.emprestar(l1, leitor, hoje=date(2026, 10, 5))
bd.devolver(e1, hoje=date(2026, 10, 15))
bd.emprestar(l2, leitor, hoje=date(2026, 11, 20))

mostrar_historico(bd, leitor)
bd.fechar()
