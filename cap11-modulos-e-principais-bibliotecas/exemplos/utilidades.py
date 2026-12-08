# Python na prática — 11. Módulos e principais bibliotecas
# Seção 11.3

"""Funções de apoio para os programas da loja."""

TAXA_ENTREGA = 12.0


def formatar_reais(valor):
    texto = f"{valor:,.2f}"
    return "R$ " + texto.replace(",", "X").replace(".", ",").replace("X", ".")


def aplicar_desconto(valor, percentual):
    return valor * (1 - percentual / 100)
