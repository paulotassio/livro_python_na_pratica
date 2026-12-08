# Python na prática — 9. Manipulação de strings
# Gabarito, Questão 4
# Valores digitados no exemplo do livro: 'Ana;8.5;7;9'

linha = input("Registro: ")
nome, n1, n2, n3 = linha.split(";")

media = (float(n1) + float(n2) + float(n3)) / 3
print(f"{nome} — média {media:.2f}")
