# Python na prática — 5. Estruturas de decisão
# Gabarito, Questão 1
# Valores digitados no exemplo do livro: '14', '9'

a = int(input("Primeiro número: "))
b = int(input("Segundo número: "))

if a > b:
    print(f"O maior é {a}.")
elif b > a:
    print(f"O maior é {b}.")
else:
    print("Os números são iguais.")
