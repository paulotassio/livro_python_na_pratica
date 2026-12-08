# Python na prática — 14. Herança e polimorfismo
# Seção 14.9

from abc import ABC, abstractmethod


class Funcionario(ABC):
    def __init__(self, nome, matricula):
        self.nome = nome
        self.matricula = matricula

    @abstractmethod
    def salario(self):
        ...

    def __str__(self):
        tipo = type(self).__name__
        return f"{self.matricula} {self.nome:<10} {tipo:<12} R$ {self.salario():>9.2f}"


class Mensalista(Funcionario):
    def __init__(self, nome, matricula, salario_mensal):
        super().__init__(nome, matricula)
        self.salario_mensal = salario_mensal

    def salario(self):
        return self.salario_mensal


class Horista(Funcionario):
    def __init__(self, nome, matricula, valor_hora, horas):
        super().__init__(nome, matricula)
        self.valor_hora = valor_hora
        self.horas = horas

    def salario(self):
        extras = max(0, self.horas - 160)
        normais = self.horas - extras
        return normais * self.valor_hora + extras * self.valor_hora * 1.5


class Comissionado(Mensalista):
    def __init__(self, nome, matricula, salario_mensal, vendas, taxa=0.03):
        super().__init__(nome, matricula, salario_mensal)
        self.vendas = vendas
        self.taxa = taxa

    def salario(self):
        return super().salario() + self.vendas * self.taxa


equipe = [
    Mensalista("Ana", 101, 5200),
    Horista("Bruno", 102, 28.0, 172),
    Comissionado("Carla", 103, 2500, 84000),
]

print("FOLHA DE PAGAMENTO")
for f in equipe:
    print(f)
print(f"Total: R$ {sum(f.salario() for f in equipe):.2f}")
