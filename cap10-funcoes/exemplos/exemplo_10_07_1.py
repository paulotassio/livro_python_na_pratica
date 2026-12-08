# Python na prática — 10. Funções
# Seção 10.7

def dobrar(numero):
    numero = numero * 2
    return numero

def incluir_bonus(notas):
    notas.append(1.0)


x = 10
resultado = dobrar(x)
print(x, resultado)

lista = [7.0, 8.5]
incluir_bonus(lista)
print(lista)
