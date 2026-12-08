# Python na prática — 14. Herança e polimorfismo
# Seção 14.5

import math


class Forma:
    def area(self):
        return 0

    def descrever(self):
        return f"{type(self).__name__} com área {self.area():.2f}"


class Quadrado(Forma):
    def __init__(self, lado):
        self.lado = lado

    def area(self):
        return self.lado ** 2


class Circulo(Forma):
    def __init__(self, raio):
        self.raio = raio

    def area(self):
        return math.pi * self.raio ** 2


class Triangulo(Forma):
    def __init__(self, base, altura):
        self.base = base
        self.altura = altura

    def area(self):
        return self.base * self.altura / 2


formas = [Quadrado(3), Circulo(2), Triangulo(6, 4)]

for forma in formas:
    print(forma.descrever())

print(f"Área total: {sum(f.area() for f in formas):.2f}")
