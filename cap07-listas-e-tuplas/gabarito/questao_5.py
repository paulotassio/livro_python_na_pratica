# Python na prática — 7. Listas e tuplas
# Gabarito, Questão 5

produtos = [
    ("Caderno", 18.9, 40),
    ("Caneta", 2.5, 0),
    ("Mochila", 129.9, 5),
    ("Régua", 4.0, 0),
]

print(f"{'Produto':<10}{'Preço':>10}{'Estoque':>9}")
for nome, preco, estoque in produtos:
    print(f"{nome:<10}{preco:>10.2f}{estoque:>9}")

sem_estoque = [nome for nome, preco, estoque in produtos if estoque == 0]
print()
print("Sem estoque:", ", ".join(sem_estoque))

total = 0
for nome, preco, estoque in produtos:
    total += preco * estoque
print(f"Valor total do estoque: R$ {total:.2f}")
