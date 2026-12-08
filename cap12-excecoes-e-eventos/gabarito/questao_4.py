# Python na prática — 12. Exceções e eventos
# Gabarito, Questão 4
# Valores digitados no exemplo do livro: '31/02/2026', 'abc', '28/02/2026'

from datetime import datetime

while True:
    texto = input("Data (dd/mm/aaaa): ")
    try:
        data = datetime.strptime(texto, "%d/%m/%Y")
        break
    except ValueError:
        print("Data inválida. Tente novamente.")

print(data.strftime("%Y-%m-%d"))
