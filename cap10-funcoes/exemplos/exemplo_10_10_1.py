# Python na prática — 10. Funções
# Seção 10.10

produtos = [("Mouse", 45.9), ("Monitor", 899.0), ("Cabo", 19.9)]

por_preco = sorted(produtos, key=lambda p: p[1])
print(por_preco)

mais_caro = max(produtos, key=lambda p: p[1])
print(mais_caro[0])
