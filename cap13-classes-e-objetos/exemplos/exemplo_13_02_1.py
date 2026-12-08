# Python na prática — 13. Classes e objetos
# Seção 13.2

class Produto:
    def __init__(self, nome, preco, estoque):
        self.nome = nome
        self.preco = preco
        self.estoque = estoque


caderno = Produto("Caderno", 18.90, 40)
caneta = Produto("Caneta", 2.50, 100)

print(caderno.nome, caderno.preco)
print(caneta.nome, caneta.estoque)
