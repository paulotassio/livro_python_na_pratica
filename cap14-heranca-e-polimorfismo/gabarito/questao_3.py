# Python na prática — 14. Herança e polimorfismo
# Gabarito, Questão 3

from abc import ABC, abstractmethod


class Imovel(ABC):
    def __init__(self, endereco, valor_venal):
        self.endereco = endereco
        self.valor_venal = valor_venal

    @abstractmethod
    def valor_iptu(self):
        ...


class Casa(Imovel):
    def valor_iptu(self):
        return self.valor_venal * 0.01


class Apartamento(Imovel):
    def valor_iptu(self):
        return self.valor_venal * 0.008 + 150


class Terreno(Imovel):
    def valor_iptu(self):
        return self.valor_venal * 0.015


imoveis = [
    Casa("Rua das Flores, 10", 350000),
    Apartamento("Av. Beira-Mar, 500, ap. 802", 480000),
    Terreno("Lote 12, Quadra B", 120000),
]

for imovel in imoveis:
    tipo = type(imovel).__name__
    print(f"{tipo:<12} {imovel.endereco:<30} R$ {imovel.valor_iptu():9.2f}")
