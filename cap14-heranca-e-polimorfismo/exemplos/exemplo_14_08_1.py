# Python na prática — 14. Herança e polimorfismo
# Seção 14.8

class ExportavelCSV:
    def para_csv(self):
        return ";".join(str(v) for v in vars(self).values())


class Pessoa:
    def __init__(self, nome, idade):
        self.nome = nome
        self.idade = idade


class Cliente(Pessoa, ExportavelCSV):
    def __init__(self, nome, idade, cidade):
        super().__init__(nome, idade)
        self.cidade = cidade


c = Cliente("Davi", 41, "Natal")
print(c.para_csv())
