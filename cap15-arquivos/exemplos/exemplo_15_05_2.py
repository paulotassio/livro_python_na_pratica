# Python na prática — 15. Arquivos
# Seção 15.5

with open("vendas.txt", "w", encoding="utf-8") as f:
    f.write("Ana;Notebook;3500.00\n")
    f.write("Bruno;Mouse;45.90\n")
    f.write("Ana;Monitor;899.00\n")
    f.write("Carla;Teclado;120.00\n")

total_por_vendedor = {}
with open("vendas.txt", encoding="utf-8") as f:
    for linha in f:
        vendedor, produto, valor = linha.strip().split(";")
        total_por_vendedor[vendedor] = total_por_vendedor.get(vendedor, 0) + float(valor)

for vendedor, total in total_por_vendedor.items():
    print(f"{vendedor:<8} R$ {total:>9.2f}")
