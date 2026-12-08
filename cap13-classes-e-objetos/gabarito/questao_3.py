# Python na prática — 13. Classes e objetos
# Gabarito, Questão 3

class Termometro:
    def __init__(self, celsius=0.0):
        self.celsius = celsius

    @property
    def celsius(self):
        return self._celsius

    @celsius.setter
    def celsius(self, valor):
        if valor < -273.15:
            raise ValueError("Temperatura abaixo do zero absoluto.")
        self._celsius = valor

    @property
    def fahrenheit(self):
        return self._celsius * 9 / 5 + 32


t = Termometro(25)
print(f"{t.celsius} °C = {t.fahrenheit} °F")

t.celsius = 100
print(f"{t.celsius} °C = {t.fahrenheit} °F")

try:
    t.celsius = -300
except ValueError as e:
    print(f"Erro: {e}")
