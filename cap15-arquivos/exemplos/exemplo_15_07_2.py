# Python na prática — 15. Arquivos
# Seção 15.7

import csv

produtos = [
    {"codigo": 1, "nome": "Caderno", "preco": 18.90},
    {"codigo": 2, "nome": "Caneta", "preco": 2.50},
]

with open("produtos.csv", "w", encoding="utf-8", newline="") as f:
    escritor = csv.DictWriter(f, fieldnames=["codigo", "nome", "preco"], delimiter=";")
    escritor.writeheader()
    escritor.writerows(produtos)

with open("produtos.csv", encoding="utf-8", newline="") as f:
    for linha in csv.DictReader(f, delimiter=";"):
        print(f"{linha['codigo']} - {linha['nome']}: R$ {float(linha['preco']):.2f}")
