# Python na prática — 14. Herança e polimorfismo
# Seção 14.2

class Funcionario:
    def __init__(self, nome, cpf):
        self.nome = nome
        self.cpf = cpf

    def apresentar(self):
        return f"{self.nome} (CPF {self.cpf})"


class Gerente(Funcionario):
    def __init__(self, nome, cpf, setor):
        super().__init__(nome, cpf)   # o Funcionario cuida de nome e CPF
        self.setor = setor            # atributo próprio do Gerente


g = Gerente("Helena", "123.456.789-00", "Vendas")
print(g.apresentar())
print(g.setor)
