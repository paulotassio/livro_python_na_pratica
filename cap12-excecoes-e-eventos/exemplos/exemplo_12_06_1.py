# Python na prática — 12. Exceções e eventos
# Seção 12.6
# Atenção: este exemplo gera um erro de propósito, para mostrar a mensagem.

def converter(texto):
    return int(texto)

def somar_textos(a, b):
    return converter(a) + converter(b)

print(somar_textos("10", "dez"))
