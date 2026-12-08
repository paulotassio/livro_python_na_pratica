# Python na prática — 17. RAD: desenvolvimento rápido de aplicações
# Seção 17.5
# Valores digitados no exemplo do livro: '1', 'Marta', '85 99999-1234', '1', 'Lázaro', '85 98888-4321', '2', '0'

visitantes = []

while True:
    opcao = input("1-Registrar 2-Listar 0-Sair: ")
    if opcao == "1":
        nome = input("Nome: ")
        telefone = input("Telefone: ")
        visitantes.append((nome, telefone))
    elif opcao == "2":
        for nome, telefone in visitantes:
            print(f"{nome} — {telefone}")
    elif opcao == "0":
        break
