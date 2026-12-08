# Python na prática — 7. Listas e tuplas
# Gabarito, Questão 2
# Valores digitados no exemplo do livro: 'Pedro', 'marta', 'Ana', 'fim'

nomes = []
while True:
    nome = input("Nome (ou fim): ")
    if nome == "fim":
        break
    nomes.append(nome)

for i, nome in enumerate(sorted(nomes, key=str.lower), start=1):
    print(f"{i}. {nome}")
print(f"Total: {len(nomes)} nome(s)")
