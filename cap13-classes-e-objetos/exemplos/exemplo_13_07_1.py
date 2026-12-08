# Python na prática — 13. Classes e objetos
# Seção 13.7

class Produto:
    def __init__(self, nome, preco):
        self.nome = nome
        self.preco = preco


class ItemPedido:
    def __init__(self, produto, quantidade):
        self.produto = produto
        self.quantidade = quantidade

    def subtotal(self):
        return self.produto.preco * self.quantidade


class Pedido:
    def __init__(self, cliente):
        self.cliente = cliente
        self.itens = []

    def adicionar(self, produto, quantidade=1):
        self.itens.append(ItemPedido(produto, quantidade))

    def total(self):
        return sum(item.subtotal() for item in self.itens)

    def imprimir(self):
        print(f"Pedido de {self.cliente}")
        for item in self.itens:
            print(f"  {item.quantidade:2} x {item.produto.nome:<10}"
                  f" R$ {item.subtotal():8.2f}")
        print(f"  Total: R$ {self.total():.2f}")


teclado = Produto("Teclado", 120.00)
mouse = Produto("Mouse", 45.90)

pedido = Pedido("Marina")
pedido.adicionar(teclado)
pedido.adicionar(mouse, 2)
pedido.imprimir()
