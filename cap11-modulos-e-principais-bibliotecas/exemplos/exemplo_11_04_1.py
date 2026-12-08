# Python na prática — 11. Módulos e principais bibliotecas
# Seção 11.4

import random

print(random.randint(1, 6))               # inteiro de 1 a 6 (dado)
print(random.random())                    # real entre 0 e 1
print(random.choice(["pedra", "papel", "tesoura"]))

numeros = list(range(1, 11))
random.shuffle(numeros)                   # embaralha a própria lista
print(numeros)

print(random.sample(range(1, 61), 6))     # 6 números diferentes de 1 a 60
