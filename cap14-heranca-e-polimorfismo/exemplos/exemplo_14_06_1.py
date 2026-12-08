# Python na prática — 14. Herança e polimorfismo
# Seção 14.6

from abc import ABC, abstractmethod


class Pagamento(ABC):
    def __init__(self, valor):
        self.valor = valor

    @abstractmethod
    def processar(self):
        """Cada forma de pagamento implementa o seu processamento."""


class Pix(Pagamento):
    def processar(self):
        print(f"Pix de R$ {self.valor:.2f} confirmado na hora.")


class Boleto(Pagamento):
    def processar(self):
        print(f"Boleto de R$ {self.valor:.2f} gerado. Compensa em até 3 dias úteis.")


for pagamento in [Pix(150), Boleto(89.9)]:
    pagamento.processar()

try:
    Pagamento(100)
except TypeError:
    print("Não é possível criar um Pagamento genérico.")
