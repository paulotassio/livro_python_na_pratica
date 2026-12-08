# Python na prática — 14. Herança e polimorfismo
# Seção 14.3

class Funcionario:
    def __init__(self, nome, salario_base):
        self.nome = nome
        self.salario_base = salario_base

    def salario(self):
        return self.salario_base

    def __str__(self):
        return f"{self.nome}: R$ {self.salario():.2f}"


class Gerente(Funcionario):
    def __init__(self, nome, salario_base, gratificacao):
        super().__init__(nome, salario_base)
        self.gratificacao = gratificacao

    def salario(self):                       # sobrescreve o método herdado
        return super().salario() + self.gratificacao


print(Funcionario("Ivo", 3000))
print(Gerente("Helena", 6000, 1500))
