# Python na prática — 11. Módulos e principais bibliotecas
# Gabarito, Questão 1

import random

somas = {}
for soma in range(2, 13):
    somas[soma] = 0

for _ in range(1000):
    soma = random.randint(1, 6) + random.randint(1, 6)
    somas[soma] += 1

for soma, vezes in somas.items():
    print(f"Soma {soma:2}: {vezes:3} vezes")
