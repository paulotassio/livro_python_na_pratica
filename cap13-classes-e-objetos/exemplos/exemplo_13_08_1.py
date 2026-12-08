# Python na prática — 13. Classes e objetos
# Seção 13.8

class ContaBancaria:
    def __init__(self, numero, titular, saldo_inicial=0.0):
        self.numero = numero
        self.titular = titular
        self._saldo = saldo_inicial
        self._extrato = []

    @property
    def saldo(self):
        return self._saldo

    def depositar(self, valor):
        if valor <= 0:
            raise ValueError("O depósito deve ser positivo.")
        self._saldo += valor
        self._extrato.append(("Depósito", valor))

    def sacar(self, valor):
        if valor <= 0:
            raise ValueError("O saque deve ser positivo.")
        if valor > self._saldo:
            raise ValueError("Saldo insuficiente.")
        self._saldo -= valor
        self._extrato.append(("Saque", -valor))

    def transferir(self, destino, valor):
        self.sacar(valor)
        destino.depositar(valor)

    def mostrar_extrato(self):
        print(f"Conta {self.numero} — {self.titular}")
        for operacao, valor in self._extrato:
            print(f"  {operacao:<10} {valor:>10.2f}")
        print(f"  {'Saldo':<10} {self._saldo:>10.2f}")


conta_ana = ContaBancaria(1001, "Ana")
conta_rui = ContaBancaria(1002, "Rui")

conta_ana.depositar(1000)
conta_ana.sacar(150)
conta_ana.transferir(conta_rui, 300)

try:
    conta_rui.sacar(500)
except ValueError as e:
    print(f"Operação recusada: {e}")

conta_ana.mostrar_extrato()
print(f"Saldo de Rui: {conta_rui.saldo:.2f}")
