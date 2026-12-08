# Python na prática — 10. Funções
# Gabarito, Questão 4
# Valores digitados no exemplo do livro: 'Programar em Python é divertido'

def contar_vogais(texto):
    total = 0
    for letra in texto.lower():
        if letra in "aeiouáàâãéêíóôõú":
            total += 1
    return total


def inverter_palavras(frase):
    palavras = frase.split()
    palavras.reverse()
    return " ".join(palavras)


frase = input("Frase: ")
print(f"Vogais: {contar_vogais(frase)}")
print(f"Invertida: {inverter_palavras(frase)}")
