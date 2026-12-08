# Python na prática — 5. Estruturas de decisão
# Seção 5.2
# Valores digitados no exemplo do livro: '15'

idade = int(input("Idade: "))

if idade >= 18:
    print("Você pode votar e tirar a carteira de motorista.")
else:
    faltam = 18 - idade
    print(f"Faltam {faltam} anos para a maioridade.")
