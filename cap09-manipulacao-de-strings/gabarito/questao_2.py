# Python na prática — 9. Manipulação de strings
# Gabarito, Questão 2
# Valores digitados no exemplo do livro: 'Socorram me subi no onibus em Marrocos'

frase = input("Frase: ")
limpa = frase.replace(" ", "").lower()

if limpa == limpa[::-1]:
    print("É um palíndromo.")
else:
    print("Não é um palíndromo.")
