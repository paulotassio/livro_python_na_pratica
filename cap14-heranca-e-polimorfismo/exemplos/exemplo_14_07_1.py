# Python na prática — 14. Herança e polimorfismo
# Seção 14.7

class Dinheiro:
    def __init__(self, valor):
        self.valor = round(valor, 2)

    def __add__(self, outro):
        return Dinheiro(self.valor + outro.valor)

    def __eq__(self, outro):
        return self.valor == outro.valor

    def __lt__(self, outro):
        return self.valor < outro.valor

    def __str__(self):
        return f"R$ {self.valor:.2f}"


a = Dinheiro(10.50)
b = Dinheiro(4.25)
print(a + b)
print(a == Dinheiro(10.5))
print(b < a)
print(*sorted([a, b, Dinheiro(7)]))
