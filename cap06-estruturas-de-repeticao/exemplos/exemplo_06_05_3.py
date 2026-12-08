# Python na prática — 6. Estruturas de repetição
# Seção 6.5

palavra = "Python"
for letra in palavra:
    print(letra, end="-")
print()

vogais = 0
for letra in "programação em python":
    if letra in "aeiouáãéêíóõú":
        vogais += 1
print(f"Vogais: {vogais}")
