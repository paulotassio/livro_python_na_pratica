# Python na prática — 13. Classes e objetos
# Seção 13.4

class Produto:
    def __init__(self, nome, preco):
        self.nome = nome
        self.preco = preco


print(Produto("Caderno", 18.90))
