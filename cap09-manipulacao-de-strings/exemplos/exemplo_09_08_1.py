# Python na prática — 9. Manipulação de strings
# Seção 9.8
# Valores digitados no exemplo do livro: 'vinte', '20'

idade = input("Idade: ")
while not idade.isdigit():
    print("Digite apenas números.")
    idade = input("Idade: ")
idade = int(idade)
print(f"Idade registrada: {idade}")
