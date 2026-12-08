# Python na prática — 8. Conjuntos e dicionários
# Seção 8.5

clientes = [
    {"nome": "Ana", "cidade": "Fortaleza", "compras": 5},
    {"nome": "Bruno", "cidade": "Recife", "compras": 2},
    {"nome": "Carla", "cidade": "Fortaleza", "compras": 8},
]

clientes.append({"nome": "Davi", "cidade": "Natal", "compras": 1})

print("Clientes de Fortaleza:")
for c in clientes:
    if c["cidade"] == "Fortaleza":
        print(f"- {c['nome']} ({c['compras']} compras)")

total = sum(c["compras"] for c in clientes)
print(f"Total de compras: {total}")
