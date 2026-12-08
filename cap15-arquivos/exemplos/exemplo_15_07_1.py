# Python na prática — 15. Arquivos
# Seção 15.7

import csv

alunos = [
    ["nome", "nota1", "nota2"],
    ["Ana", 8.5, 9.0],
    ["Bruno", 6.0, 7.5],
    ["Carla; a monitora", 9.5, 10.0],
]

with open("alunos.csv", "w", encoding="utf-8", newline="") as f:
    escritor = csv.writer(f, delimiter=";")
    escritor.writerows(alunos)

with open("alunos.csv", encoding="utf-8", newline="") as f:
    leitor = csv.reader(f, delimiter=";")
    cabecalho = next(leitor)          # lê e pula a primeira linha
    for nome, n1, n2 in leitor:
        media = (float(n1) + float(n2)) / 2
        print(f"{nome}: {media:.2f}")
