# Python na prática — 1. Linguagens e paradigmas de programação
# Seção 1.3

class Conta:
    def __init__(self, saldo):
        self.saldo = saldo

    def depositar(self, valor):
        self.saldo = self.saldo + valor
