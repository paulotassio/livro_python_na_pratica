# Python na prática — 10. Funções
# Gabarito, Questão 5

def calcular_parcelas(valor, parcelas=1, juros=0):
    total = valor * (1 + juros / 100 * parcelas)
    return total / parcelas, total


for qtd, taxa in [(1, 0), (6, 0), (10, 2)]:
    parcela, total = calcular_parcelas(1200, qtd, taxa)
    print(f"{qtd:2}x de R$ {parcela:8.2f} — total R$ {total:8.2f}")
