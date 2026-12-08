# Python na prática — 14. Herança e polimorfismo
# Gabarito, Questão 1

class Veiculo:
    def __init__(self, marca, modelo):
        self.marca = marca
        self.modelo = modelo

    def descricao(self):
        return f"{self.marca} {self.modelo}"


class Carro(Veiculo):
    def __init__(self, marca, modelo, portas):
        super().__init__(marca, modelo)
        self.portas = portas

    def descricao(self):
        return f"{super().descricao()}, {self.portas} portas"


class Moto(Veiculo):
    def __init__(self, marca, modelo, cilindradas):
        super().__init__(marca, modelo)
        self.cilindradas = cilindradas

    def descricao(self):
        return f"{super().descricao()}, {self.cilindradas} cc"


for v in [Carro("Fiat", "Argo", 4), Moto("Honda", "CG", 160)]:
    print(v.descricao())
