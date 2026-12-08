# Python na prática — 7. Listas e tuplas
# Gabarito, Questão 4
# Valores digitados no exemplo do livro: '7', '12', '3', '8', '21', '4'

pares = []
impares = []

for i in range(6):
    n = int(input(f"{i + 1}º número: "))
    if n % 2 == 0:
        pares.append(n)
    else:
        impares.append(n)

pares.sort()
impares.sort()
print(f"Pares: {pares}")
print(f"Ímpares: {impares}")
