# Python na prática — 12. Exceções e eventos
# Seção 12.5

def sacar(saldo, valor):
    if valor <= 0:
        raise ValueError("O valor do saque deve ser positivo.")
    if valor > saldo:
        raise ValueError("Saldo insuficiente.")
    return saldo - valor


saldo = 500.0
for valor in [200, -50, 1000]:
    try:
        saldo = sacar(saldo, valor)
        print(f"Saque de {valor} realizado. Saldo: {saldo}")
    except ValueError as e:
        print(f"Saque de {valor} recusado: {e}")
