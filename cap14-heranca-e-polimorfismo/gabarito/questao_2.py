# Python na prática — 14. Herança e polimorfismo
# Gabarito, Questão 2

class Conta:
    def __init__(self, titular, saldo=0.0):
        self.titular = titular
        self.saldo = saldo

    def depositar(self, valor):
        self.saldo += valor

    def disponivel(self):
        return self.saldo

    def sacar(self, valor):
        if valor > self.disponivel():
            raise ValueError(f"Saque de {valor:.2f} negado para {self.titular}.")
        self.saldo -= valor


class ContaEspecial(Conta):
    def __init__(self, titular, saldo=0.0, limite=500.0):
        super().__init__(titular, saldo)
        self.limite = limite

    def disponivel(self):
        return self.saldo + self.limite


comum = Conta("Ana", 300)
especial = ContaEspecial("Bia", 300, limite=500)

for conta in [comum, especial]:
    try:
        conta.sacar(600)
        print(f"{conta.titular}: saque realizado, saldo {conta.saldo:.2f}")
    except ValueError as e:
        print(e)
