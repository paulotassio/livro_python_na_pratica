# Python na prática — 12. Exceções e eventos
# Seção 12.5

class SaldoInsuficienteError(Exception):
    pass


def sacar(saldo, valor):
    if valor > saldo:
        raise SaldoInsuficienteError(f"Faltam R$ {valor - saldo:.2f}.")
    return saldo - valor


try:
    sacar(100, 250)
except SaldoInsuficienteError as e:
    print(f"Operação negada. {e}")
