# Python na prática — 13. Classes e objetos
# Seção 13.6

class Produto:
    def __init__(self, nome, preco):
        self.nome = nome
        self.preco = preco        # já passa pela validação abaixo

    @property
    def preco(self):
        return self._preco

    @preco.setter
    def preco(self, valor):
        if valor < 0:
            raise ValueError("O preço não pode ser negativo.")
        self._preco = valor


p = Produto("Caderno", 18.90)
print(p.preco)
p.preco = 21.50
print(p.preco)

try:
    p.preco = -50
except ValueError as e:
    print(f"Erro: {e}")
print(p.preco)
