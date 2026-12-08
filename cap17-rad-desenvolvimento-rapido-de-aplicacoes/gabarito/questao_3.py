# Python na prática — 17. RAD: desenvolvimento rápido de aplicações
# Gabarito, Questão 3
# Valores digitados no exemplo do livro: '1', 'Furadeira', 'Seu Raimundo', '1', 'Escada', 'Dona Socorro', '2', '0'

emprestimos = []

while True:
    opcao = input("1-Emprestar 2-Listar 0-Sair: ")
    if opcao == "1":
        ferramenta = input("Ferramenta: ")
        pessoa = input("Emprestada para: ")
        emprestimos.append((ferramenta, pessoa))
    elif opcao == "2":
        for ferramenta, pessoa in emprestimos:
            print(f"{ferramenta} está com {pessoa}")
    elif opcao == "0":
        break
