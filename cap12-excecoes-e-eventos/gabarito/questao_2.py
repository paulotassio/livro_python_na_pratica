# Python na prática — 12. Exceções e eventos
# Gabarito, Questão 2
# Valores digitados no exemplo do livro: '7'

precos = [19.9, 5.5, 32.0, 8.75]

try:
    posicao = int(input(f"Posição do produto (0 a {len(precos) - 1}): "))
    print(f"Preço: R$ {precos[posicao]:.2f}")
except ValueError:
    print("A posição deve ser um número inteiro.")
except IndexError:
    print("Não existe produto nessa posição.")
