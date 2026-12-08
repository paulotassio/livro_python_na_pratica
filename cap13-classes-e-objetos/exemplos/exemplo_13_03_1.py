# Python na prática — 13. Classes e objetos
# Seção 13.3

class Produto:
    def __init__(self, nome, preco, estoque):
        self.nome = nome
        self.preco = preco
        self.estoque = estoque

    def valor_em_estoque(self):
        return self.preco * self.estoque

    def vender(self, quantidade):
        if quantidade > self.estoque:
            print(f"Estoque insuficiente de {self.nome}.")
            return False
        self.estoque -= quantidade
        return True

    def reajustar(self, percentual):
        self.preco *= 1 + percentual / 100


caderno = Produto("Caderno", 20.00, 40)
caderno.vender(15)
caderno.reajustar(10)
print(f"{caderno.nome}: {caderno.estoque} unidades a R$ {caderno.preco:.2f}")
print(f"Valor em estoque: R$ {caderno.valor_em_estoque():.2f}")
caderno.vender(100)
