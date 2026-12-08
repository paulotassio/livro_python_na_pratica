# Python na prática — 5. Estruturas de decisão
# Seção 5.5
# Valores digitados no exemplo do livro: '2500', '1800'

saldo = float(input("Saldo da conta: "))
saque = float(input("Valor do saque: "))

if saque <= saldo:
    if saque <= 1000:
        saldo -= saque
        print(f"Saque realizado. Novo saldo: R$ {saldo:.2f}")
    else:
        print("O limite por saque é de R$ 1000.00.")
else:
    print("Saldo insuficiente.")
