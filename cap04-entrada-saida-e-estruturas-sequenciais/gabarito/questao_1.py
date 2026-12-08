# Python na prática — 4. Entrada, saída e estruturas sequenciais
# Gabarito, Questão 1
# Valores digitados no exemplo do livro: 'Rafael', '1998'

nome = input("Nome: ")
ano_nascimento = int(input("Ano de nascimento: "))

idade = 2026 - ano_nascimento

print(f"Olá, {nome}! Em 2026 você completa {idade} anos.")
