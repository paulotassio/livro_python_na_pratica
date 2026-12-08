# Python na prática — 5. Estruturas de decisão
# Gabarito, Questão 5
# Valores digitados no exemplo do livro: '5', '5', '8'

a = float(input("Lado A: "))
b = float(input("Lado B: "))
c = float(input("Lado C: "))

if a < b + c and b < a + c and c < a + b:
    if a == b == c:
        print("Triângulo equilátero.")
    elif a == b or a == c or b == c:
        print("Triângulo isósceles.")
    else:
        print("Triângulo escaleno.")
else:
    print("Esses lados não formam um triângulo.")
