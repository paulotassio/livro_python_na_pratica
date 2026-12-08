# Python na prática — 11. Módulos e principais bibliotecas
# Gabarito, Questão 3

import math


def area_quadrado(lado):
    return lado ** 2


def area_triangulo(base, altura):
    return base * altura / 2


def area_circulo(raio):
    return math.pi * raio ** 2


if __name__ == "__main__":
    print(area_quadrado(2))
    print(area_triangulo(2, 2))
    print(round(area_circulo(1), 2))
