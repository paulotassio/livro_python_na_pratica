# Python na prática — 5. Estruturas de decisão
# Seção 5.8
# Valores digitados no exemplo do livro: 'sábado'

dia = input("Dia da semana: ")

match dia:
    case "sábado" | "domingo":
        print("Fim de semana")
    case _:
        print("Dia útil")
