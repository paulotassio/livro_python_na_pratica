# Python na prática — 12. Exceções e eventos
# Seção 12.2
# Valores digitados no exemplo do livro: 'doze'

try:
    idade = int(input("Idade: "))
    print(f"Daqui a 5 anos você terá {idade + 5} anos.")
except ValueError:
    print("Erro: digite a idade usando apenas números.")

print("O programa continua normalmente.")
