# Python na prática — 15. Arquivos
# Gabarito, Questão 4

import csv

# Cria o arquivo de entrada
with open("notas.csv", "w", encoding="utf-8", newline="") as f:
    escritor = csv.writer(f, delimiter=";")
    escritor.writerow(["aluno", "nota1", "nota2", "nota3"])
    escritor.writerows([
        ["Ana", 8, 9, 7.5],
        ["Bruno", 5, 6, 4.5],
        ["Carla", 10, 9.5, 9],
        ["Davi", 7, 6.5, 7],
    ])

# Lê, calcula e grava o resultado
with open("notas.csv", encoding="utf-8", newline="") as entrada, \
     open("resultado.csv", "w", encoding="utf-8", newline="") as saida:
    leitor = csv.DictReader(entrada, delimiter=";")
    escritor = csv.DictWriter(saida, fieldnames=["aluno", "media", "situacao"],
                              delimiter=";")
    escritor.writeheader()
    for linha in leitor:
        notas = [float(linha[c]) for c in ("nota1", "nota2", "nota3")]
        media = sum(notas) / 3
        escritor.writerow({
            "aluno": linha["aluno"],
            "media": f"{media:.2f}",
            "situacao": "Aprovado" if media >= 7 else "Reprovado",
        })

with open("resultado.csv", encoding="utf-8") as f:
    print(f.read(), end="")
