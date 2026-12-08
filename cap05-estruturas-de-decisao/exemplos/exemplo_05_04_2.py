# Python na prática — 5. Estruturas de decisão
# Seção 5.4
# Valores digitados no exemplo do livro: 'S'

resposta = input("Deseja continuar? (S/N) ")

if resposta == "S" or resposta == "s":
    print("Continuando...")
else:
    print("Encerrando.")

if resposta in "Ss":
    print("Mesma verificação, escrita de outra forma.")
