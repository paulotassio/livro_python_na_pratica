# Python na prática — 7. Listas e tuplas
# Seção 7.6
# Valores digitados no exemplo do livro: '8.5', '7', '9.5', '6'

notas = []
for i in range(4):
    nota = float(input(f"Nota do {i + 1}º bimestre: "))
    notas.append(nota)

media = sum(notas) / len(notas)
print(f"Notas: {notas}")
print(f"Média: {media:.2f}")
print(f"Maior nota: {max(notas)}")
