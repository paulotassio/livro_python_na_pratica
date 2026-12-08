# Python na prática — 4. Entrada, saída e estruturas sequenciais
# Gabarito, Questão 5
# Valores digitados no exemplo do livro: '250'

import math

area = float(input("Área a pintar (m²): "))

litros = area / 6
latas = math.ceil(litros / 18)
custo = latas * 320.00

print(f"Litros necessários: {litros:.2f}")
print(f"Latas de 18 L: {latas}")
print(f"Custo total: R$ {custo:.2f}")
