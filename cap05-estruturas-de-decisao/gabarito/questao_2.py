# Python na prática — 5. Estruturas de decisão
# Gabarito, Questão 2
# Valores digitados no exemplo do livro: '85', '1.70'

peso = float(input("Peso (kg): "))
altura = float(input("Altura (m): "))

imc = peso / altura ** 2

if imc < 18.5:
    classificacao = "Abaixo do peso"
elif imc < 25:
    classificacao = "Peso normal"
elif imc < 30:
    classificacao = "Sobrepeso"
else:
    classificacao = "Obesidade"

print(f"IMC: {imc:.1f} — {classificacao}")
