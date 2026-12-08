# Python na prática — 8. Conjuntos e dicionários
# Gabarito, Questão 3
# Valores digitados no exemplo do livro: 'Ana', '85 99999-1111', 'Bruno', '85 98888-2222', '', 'Bruno'

agenda = {}

while True:
    nome = input("Nome (Enter para terminar): ")
    if not nome:
        break
    agenda[nome] = input("Telefone: ")

procura = input("Pesquisar nome: ")
telefone = agenda.get(procura)
if telefone:
    print(f"{procura}: {telefone}")
else:
    print("Contato não encontrado")
