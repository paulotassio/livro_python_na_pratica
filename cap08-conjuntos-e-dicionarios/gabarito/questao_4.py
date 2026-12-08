# Python na prática — 8. Conjuntos e dicionários
# Gabarito, Questão 4
# Valores digitados no exemplo do livro: 'O sol nasce e o sol se põe'

frase = input("Frase: ")

contagem = {}
for palavra in frase.lower().split():
    contagem[palavra] = contagem.get(palavra, 0) + 1

for palavra in sorted(contagem):
    print(f"{palavra}: {contagem[palavra]}")
