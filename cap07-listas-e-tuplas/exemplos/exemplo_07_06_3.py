# Python na prática — 7. Listas e tuplas
# Seção 7.6

produtos = ["Teclado", "Mouse", "Monitor"]
precos = [120.0, 45.9, 899.0]
for produto, preco in zip(produtos, precos):
    print(f"{produto:<10} R$ {preco:>8.2f}")
