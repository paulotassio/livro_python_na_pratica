# Python na prática — 9. Manipulação de strings
# Seção 9.7
# Valores digitados no exemplo do livro: '07/12/2026'

data = input("Data (dd/mm/aaaa): ")
dia, mes, ano = data.split("/")
print("-".join([ano, mes, dia]))
