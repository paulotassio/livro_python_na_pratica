# Python na prática — 14. Herança e polimorfismo
# Gabarito, Questão 4

import math


class Fracao:
    def __init__(self, numerador, denominador):
        divisor = math.gcd(numerador, denominador)
        self.num = numerador // divisor
        self.den = denominador // divisor

    def __add__(self, outra):
        return Fracao(self.num * outra.den + outra.num * self.den,
                      self.den * outra.den)

    def __mul__(self, outra):
        return Fracao(self.num * outra.num, self.den * outra.den)

    def __eq__(self, outra):
        return self.num == outra.num and self.den == outra.den

    def __str__(self):
        return f"{self.num}/{self.den}"


print(Fracao(1, 2) + Fracao(1, 4))
print(Fracao(2, 3) * Fracao(3, 4))
print(Fracao(1, 2) == Fracao(2, 4))
