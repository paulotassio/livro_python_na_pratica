# Python na prática — 8. Conjuntos e dicionários
# Seção 8.4

votos = ["azul", "verde", "azul", "amarelo", "azul", "verde"]

contagem = {}
for cor in votos:
    contagem[cor] = contagem.get(cor, 0) + 1

print(contagem)
mais_votada = max(contagem, key=contagem.get)
print(f"Mais votada: {mais_votada} ({contagem[mais_votada]} votos)")
