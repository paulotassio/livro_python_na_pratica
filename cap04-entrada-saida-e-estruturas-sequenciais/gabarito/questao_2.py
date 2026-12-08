# Python na prática — 4. Entrada, saída e estruturas sequenciais
# Gabarito, Questão 2
# Valores digitados no exemplo do livro: '250', '12'

valor = float(input("Valor da compra (R$): "))
percentual = float(input("Desconto (%): "))

desconto = valor * percentual / 100
valor_final = valor - desconto

print(f"Desconto: R$ {desconto:.2f}")
print(f"Valor final: R$ {valor_final:.2f}")
