# Python na prática — 13. Classes e objetos
# Gabarito, Questão 4

class Carrinho:
    FRETE_GRATIS_A_PARTIR = 200
    VALOR_FRETE = 19.90

    def __init__(self):
        self.itens = []

    def adicionar(self, produto, preco, quantidade=1):
        self.itens.append((produto, preco, quantidade))

    def remover(self, produto):
        self.itens = [item for item in self.itens if item[0] != produto]

    def subtotal(self):
        return sum(preco * qtd for _, preco, qtd in self.itens)

    def total(self):
        valor = self.subtotal()
        if valor < self.FRETE_GRATIS_A_PARTIR:
            valor += self.VALOR_FRETE
        return valor

    def listar(self):
        for produto, preco, qtd in self.itens:
            print(f"{qtd} x {produto:<12} R$ {preco * qtd:7.2f}")
        print(f"Total com frete: R$ {self.total():.2f}")


c = Carrinho()
c.adicionar("Livro", 59.90)
c.adicionar("Marca-texto", 4.50, 3)
c.adicionar("Mochila", 149.90)
c.remover("Mochila")
c.listar()
