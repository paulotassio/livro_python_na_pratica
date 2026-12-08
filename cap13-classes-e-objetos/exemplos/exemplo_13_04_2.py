# Python na prática — 13. Classes e objetos
# Seção 13.4

class Produto:
    def __init__(self, nome, preco):
        self.nome = nome
        self.preco = preco

    def __str__(self):
        return f"{self.nome} (R$ {self.preco:.2f})"


caderno = Produto("Caderno", 18.90)
print(caderno)
print(f"Produto escolhido: {caderno}")
