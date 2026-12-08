# Python na prática — 3. Variáveis, tipos de dados e expressões
# Gabarito, Questão 5

nota1 = 6.5
nota2 = 8.0
nota3 = 7.0

media = (nota1 + nota2 + nota3) / 3
menor_nota = min(nota1, nota2, nota3)
aprovado = media >= 7 and menor_nota >= 5

print("Média:", round(media, 2))
print("Aprovado:", aprovado)
