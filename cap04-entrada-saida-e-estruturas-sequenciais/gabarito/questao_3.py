# Python na prática — 4. Entrada, saída e estruturas sequenciais
# Gabarito, Questão 3
# Valores digitados no exemplo do livro: '72', '1.75'

peso = float(input("Peso (kg): "))
altura = float(input("Altura (m): "))

imc = peso / altura ** 2

print(f"Seu IMC é {imc:.1f}")
