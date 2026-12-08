# Python na prática — 7. Listas e tuplas
# Gabarito, Questão 1
# Valores digitados no exemplo do livro: '12', '5', '30', '8', '15'

numeros = []
for i in range(5):
    numeros.append(int(input(f"{i + 1}º número: ")))

print(f"Lista: {numeros}")
print(f"Maior: {max(numeros)}")
print(f"Menor: {min(numeros)}")
print(f"Soma: {sum(numeros)}")
print(f"Média: {sum(numeros) / len(numeros):.2f}")
