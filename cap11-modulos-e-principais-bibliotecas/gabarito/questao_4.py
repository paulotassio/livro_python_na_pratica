# Python na prática — 11. Módulos e principais bibliotecas
# Gabarito, Questão 4

import random
import string


def gerar_senha(tamanho=10):
    caracteres = string.ascii_letters + string.digits
    senha = ""
    for _ in range(tamanho):
        senha += random.choice(caracteres)
    return senha


print(gerar_senha())
print(gerar_senha(16))
