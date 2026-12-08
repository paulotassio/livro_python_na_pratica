# Python na prática — 13. Classes e objetos
# Gabarito, Questão 1

class Retangulo:
    def __init__(self, base, altura):
        self.base = base
        self.altura = altura

    def area(self):
        return self.base * self.altura

    def perimetro(self):
        return 2 * (self.base + self.altura)

    def __str__(self):
        return f"Retângulo {self.base} x {self.altura}"


for r in [Retangulo(4, 3), Retangulo(10, 2.5)]:
    print(f"{r}: área {r.area()}, perímetro {r.perimetro()}")
