# Python na prática — 6. Estruturas de repetição
# Gabarito, Questão 3
# Valores digitados no exemplo do livro: '34', '15', '62', '17', '0'

quantidade = 0
soma = 0
maiores = 0

idade = int(input("Idade (0 para encerrar): "))
while idade != 0:
    quantidade += 1
    soma += idade
    if idade >= 18:
        maiores += 1
    idade = int(input("Idade (0 para encerrar): "))

if quantidade > 0:
    print(f"Pessoas cadastradas: {quantidade}")
    print(f"Média de idade: {soma / quantidade:.1f}")
    print(f"Maiores de idade: {maiores}")
else:
    print("Nenhuma pessoa foi cadastrada.")
