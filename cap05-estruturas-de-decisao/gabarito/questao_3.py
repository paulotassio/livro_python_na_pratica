# Python na prática — 5. Estruturas de decisão
# Gabarito, Questão 3
# Valores digitados no exemplo do livro: '1900'

ano = int(input("Ano: "))

if (ano % 4 == 0 and ano % 100 != 0) or ano % 400 == 0:
    print(f"{ano} é bissexto.")
else:
    print(f"{ano} não é bissexto.")
