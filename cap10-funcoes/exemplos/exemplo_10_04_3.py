# Python na prática — 10. Funções
# Seção 10.4

def estatisticas(valores):
    return min(valores), max(valores), sum(valores) / len(valores)


menor, maior, media = estatisticas([12, 30, 7, 25])
print(f"Menor: {menor}, maior: {maior}, média: {media:.1f}")
