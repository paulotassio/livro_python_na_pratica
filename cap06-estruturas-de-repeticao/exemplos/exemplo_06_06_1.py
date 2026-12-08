# Python na prática — 6. Estruturas de repetição
# Seção 6.6
# Valores digitados no exemplo do livro: '1234', '9999', '4321'

SENHA = "4321"
tentativas = 0

while True:
    senha = input("Senha: ")
    tentativas += 1
    if senha == SENHA:
        print("Acesso liberado!")
        break
    if tentativas == 3:
        print("Conta bloqueada.")
        break
    print("Senha incorreta. Tente novamente.")
