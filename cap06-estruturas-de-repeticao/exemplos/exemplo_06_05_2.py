# Python na prática — 6. Estruturas de repetição
# Seção 6.5
# Valores digitados no exemplo do livro: '7'

numero = int(input("Tabuada do número: "))

for i in range(1, 11):
    print(f"{numero} x {i:2} = {numero * i:3}")
