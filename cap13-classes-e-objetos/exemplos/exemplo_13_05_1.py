# Python na prática — 13. Classes e objetos
# Seção 13.5

class Funcionario:
    empresa = "Tech Solutions"   # atributo de classe
    total = 0                    # quantos funcionários foram criados

    def __init__(self, nome, salario):
        self.nome = nome         # atributos de instância
        self.salario = salario
        Funcionario.total += 1


a = Funcionario("Ana", 5200)
b = Funcionario("Bruno", 4300)
print(a.nome, "-", a.empresa)
print(b.nome, "-", b.empresa)
print(f"Funcionários cadastrados: {Funcionario.total}")
