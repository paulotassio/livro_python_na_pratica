# Python na prática — 6. Estruturas de repetição
# Gabarito, Questão 1

soma = 0
for n in range(2, 51, 2):
    print(n, end=" ")
    soma += n
print()
print(f"Soma dos pares: {soma}")
