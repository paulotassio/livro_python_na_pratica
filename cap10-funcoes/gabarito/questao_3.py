# Python na prática — 10. Funções
# Gabarito, Questão 3

def formatar_reais(valor):
    texto = f"{valor:,.2f}"
    texto = texto.replace(",", "X").replace(".", ",").replace("X", ".")
    return f"R$ {texto}"


print(formatar_reais(1234.56))
print(formatar_reais(0.5))
print(formatar_reais(1000000))
