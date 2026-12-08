# Python na prática — 16. Python com banco de dados
# Gabarito, Questão 5

from banco_tarefas import BancoTarefas

bd = BancoTarefas()
bd.incluir("Entregar relatório", "2026-12-15")
id_compras = bd.incluir("Fazer compras", "2026-12-08")
bd.incluir("Revisar capítulo 16", "2026-12-10")

bd.concluir(id_compras)

print("Tarefas pendentes:")
for id_, descricao, prazo in bd.listar_pendentes():
    print(f"  {id_} - {descricao} (prazo {prazo})")

bd.fechar()
