# Python na prática — 10. Funções
# Seção 10.9

def converter_moeda(valor: float, cotacao: float) -> float:
    """Converte um valor em reais para outra moeda.

    valor: quantia em reais.
    cotacao: quantos reais vale uma unidade da outra moeda.
    """
    return round(valor / cotacao, 2)


print(converter_moeda(1000, 5.25))
