# Python na prática — 10. Funções
# Seção 10.4

def calcular_media(n1, n2, n3):
    return (n1 + n2 + n3) / 3


media_ana = calcular_media(8, 7.5, 9)
media_bia = calcular_media(6, 5, 7.5)

print(f"Ana: {media_ana:.2f}")
print(f"Bia: {media_bia:.2f}")
print(f"Média da turma: {(media_ana + media_bia) / 2:.2f}")
