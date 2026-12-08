# Python na prática — 8. Conjuntos e dicionários
# Gabarito, Questão 5

funcionarios = [
    {"nome": "Ana", "setor": "TI", "salario": 6500},
    {"nome": "Bruno", "setor": "RH", "salario": 4200},
    {"nome": "Carla", "setor": "TI", "salario": 7300},
    {"nome": "Davi", "setor": "Vendas", "salario": 3900},
    {"nome": "Elisa", "setor": "RH", "salario": 4800},
]

folha = {}
for f in funcionarios:
    setor = f["setor"]
    folha[setor] = folha.get(setor, 0) + f["salario"]

for setor, total in folha.items():
    print(f"{setor:<8} R$ {total:>9.2f}")

maior = max(folha, key=folha.get)
print(f"Maior folha: {maior}")
