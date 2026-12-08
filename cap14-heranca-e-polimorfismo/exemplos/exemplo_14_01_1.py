# Python na prática — 14. Herança e polimorfismo
# Seção 14.1

class Animal:
    def __init__(self, nome):
        self.nome = nome

    def dormir(self):
        print(f"{self.nome} está dormindo.")


class Cachorro(Animal):
    def latir(self):
        print(f"{self.nome}: Au, au!")


rex = Cachorro("Rex")
rex.dormir()     # método herdado de Animal
rex.latir()      # método próprio de Cachorro
