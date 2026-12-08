# Python na prática — 6. Estruturas de repetição
# Seção 6.8
# Valores digitados no exemplo do livro: '1', '500', '2', '120', '3', '2', '900', '0'

saldo = 0.0

while True:
    print()
    print("1 - Depositar | 2 - Sacar | 3 - Ver saldo | 0 - Sair")
    opcao = input("Opção: ")

    match opcao:
        case "1":
            valor = float(input("Valor do depósito: "))
            saldo += valor
        case "2":
            valor = float(input("Valor do saque: "))
            if valor <= saldo:
                saldo -= valor
            else:
                print("Saldo insuficiente.")
        case "3":
            print(f"Saldo atual: R$ {saldo:.2f}")
        case "0":
            print("Até logo!")
            break
        case _:
            print("Opção inválida.")
