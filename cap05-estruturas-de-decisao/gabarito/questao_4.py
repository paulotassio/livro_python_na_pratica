# Python na prática — 5. Estruturas de decisão
# Gabarito, Questão 4
# Valores digitados no exemplo do livro: '300', '1'

valor = float(input("Valor da compra (R$): "))
print("1 - Pix (10% de desconto)")
print("2 - Débito (5% de desconto)")
print("3 - Crédito em até 3x (sem desconto)")
opcao = input("Forma de pagamento: ")

match opcao:
    case "1":
        print(f"Valor final: R$ {valor * 0.90:.2f}")
    case "2":
        print(f"Valor final: R$ {valor * 0.95:.2f}")
    case "3":
        print(f"Valor final: R$ {valor:.2f} (3x de R$ {valor / 3:.2f})")
    case _:
        print("Opção de pagamento inválida.")
