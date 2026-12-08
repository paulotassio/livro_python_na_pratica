# Python na prática — 8. Conjuntos e dicionários
# Seção 8.3

vendas = {"Bruno": 3200, "Ana": 4100, "Carla": 2800}

for nome in sorted(vendas):
    print(nome, vendas[nome])

print()
ranking = sorted(vendas.items(), key=lambda par: par[1], reverse=True)
for posicao, (nome, valor) in enumerate(ranking, start=1):
    print(f"{posicao}º {nome}: R$ {valor}")
