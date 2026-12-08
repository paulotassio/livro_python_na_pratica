# Python na prática — 12. Exceções e eventos
# Gabarito, Questão 1
# Valores digitados no exemplo do livro: 'quinze', '45', '15'

def ler_inteiro(mensagem, minimo, maximo):
    while True:
        try:
            valor = int(input(mensagem))
        except ValueError:
            print("Isso não é um número inteiro.")
            continue
        if minimo <= valor <= maximo:
            return valor
        print(f"Digite um valor entre {minimo} e {maximo}.")


dia = ler_inteiro("Dia do mês: ", 1, 31)
print(f"Dia escolhido: {dia}")
