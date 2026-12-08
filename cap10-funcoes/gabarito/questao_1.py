# Python na prática — 10. Funções
# Gabarito, Questão 1
# Valores digitados no exemplo do livro: '3', '4', '2.5'

import math


def area_circulo(raio):
    return math.pi * raio ** 2


def area_retangulo(base, altura):
    return base * altura


raio = float(input("Raio do círculo: "))
base = float(input("Base do retângulo: "))
altura = float(input("Altura do retângulo: "))

print(f"Área do círculo: {area_circulo(raio):.2f}")
print(f"Área do retângulo: {area_retangulo(base, altura):.2f}")
