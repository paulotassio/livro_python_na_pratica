# Python na prática — 10. Funções
# Seção 10.5

def preco_final(valor, desconto=0, frete=15.0):
    return valor - valor * desconto / 100 + frete


print(preco_final(200, frete=0))
print(preco_final(frete=25, valor=100, desconto=5))
