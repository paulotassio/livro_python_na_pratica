# Python na prática — 10. Funções
# Seção 10.10

def pelo_nome(produto):
    return produto[0]


produtos = [("Mouse", 45.9), ("Monitor", 899.0), ("Cabo", 19.9)]
print(sorted(produtos, key=pelo_nome))
