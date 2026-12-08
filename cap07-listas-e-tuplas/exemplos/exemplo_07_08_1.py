# Python na prática — 7. Listas e tuplas
# Seção 7.8

boletim = [
    ["Ana", 8.0, 9.5],
    ["Bruno", 6.5, 7.0],
    ["Carla", 9.0, 8.0],
]

print(boletim[1][0])     # linha 1, coluna 0
print(boletim[2][2])     # linha 2, coluna 2

for aluno in boletim:
    nome = aluno[0]
    media = (aluno[1] + aluno[2]) / 2
    print(f"{nome}: {media:.2f}")
