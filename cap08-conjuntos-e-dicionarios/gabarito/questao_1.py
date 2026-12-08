# Python na prática — 8. Conjuntos e dicionários
# Gabarito, Questão 1
# Valores digitados no exemplo do livro: '4', '7', '4', '1', '9', '7', '4', '2'

valores = set()
for i in range(8):
    valores.add(int(input(f"{i + 1}º número: ")))

print(f"Valores diferentes: {len(valores)}")
print(f"São eles: {sorted(valores)}")
