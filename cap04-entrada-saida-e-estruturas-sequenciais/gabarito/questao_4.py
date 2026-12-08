# Python na prática — 4. Entrada, saída e estruturas sequenciais
# Gabarito, Questão 4
# Valores digitados no exemplo do livro: '3725'

total = int(input("Total de segundos: "))

horas = total // 3600
resto = total % 3600
minutos = resto // 60
segundos = resto % 60

print(f"{horas:02}:{minutos:02}:{segundos:02}")
