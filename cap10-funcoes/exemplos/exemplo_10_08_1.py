# Python na prática — 10. Funções
# Seção 10.8

def somar(*numeros):
    total = 0
    for n in numeros:
        total += n
    return total


def ficha(nome, **dados):
    print(f"Ficha de {nome}")
    for chave, valor in dados.items():
        print(f"  {chave}: {valor}")


print(somar(1, 2))
print(somar(5, 10, 15, 20))
ficha("Ana", idade=30, cidade="Fortaleza")
