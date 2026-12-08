# Python na prática — 6. Estruturas de repetição
# Gabarito, Questão 2
# Valores digitados no exemplo do livro: '-3', '5'

n = int(input("Número: "))
while n < 0:
    print("Digite um número positivo.")
    n = int(input("Número: "))

fatorial = 1
for i in range(n, 1, -1):
    fatorial *= i

print(f"{n}! = {fatorial}")
