# Python na prática — 12. Exceções e eventos
# Seção 12.2

def ler_float(mensagem):
    while True:
        try:
            return float(input(mensagem))
        except ValueError:
            print("Valor inválido. Tente novamente.")
