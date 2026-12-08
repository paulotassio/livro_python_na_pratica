# Python na prática — 8. Conjuntos e dicionários
# Seção 8.5

turma = {
    "Ana": [8.0, 9.5, 7.0],
    "Bruno": [6.0, 5.5, 7.5],
}

for nome, notas in turma.items():
    media = sum(notas) / len(notas)
    print(f"{nome}: média {media:.2f}")
