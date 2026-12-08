# Python na prática — 8. Conjuntos e dicionários
# Seção 8.3

precos = {"pão": 0.80, "leite": 5.49, "manteiga": 12.90}

for produto in precos:              # percorre as chaves
    print(produto, end=" ")
print()

print(list(precos.values()))

for produto, preco in precos.items():
    print(f"{produto:<10} R$ {preco:6.2f}")

print(f"Soma dos preços: R$ {sum(precos.values()):.2f}")
