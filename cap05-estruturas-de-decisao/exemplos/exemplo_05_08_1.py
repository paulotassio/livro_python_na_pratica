# Python na prática — 5. Estruturas de decisão
# Seção 5.8
# Valores digitados no exemplo do livro: '3'

opcao = input("Escolha uma opção (1 a 4): ")

match opcao:
    case "1":
        print("Cadastrar cliente")
    case "2":
        print("Listar clientes")
    case "3":
        print("Excluir cliente")
    case "4":
        print("Sair")
    case _:
        print("Opção inválida")
