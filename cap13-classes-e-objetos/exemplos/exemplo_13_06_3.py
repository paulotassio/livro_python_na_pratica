# Python na prática — 13. Classes e objetos
# Seção 13.6

class Retangulo:
    def __init__(self, base, altura):
        self.base = base
        self.altura = altura

    @property
    def area(self):
        return self.base * self.altura


r = Retangulo(4, 2.5)
print(r.area)
r.base = 10
print(r.area)
