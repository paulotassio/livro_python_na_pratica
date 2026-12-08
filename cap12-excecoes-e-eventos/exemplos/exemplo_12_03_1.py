# Python na prática — 12. Exceções e eventos
# Seção 12.3
# Valores digitados no exemplo do livro: '10', '0'

try:
    a = float(input("Dividendo: "))
    b = float(input("Divisor: "))
    print(f"Resultado: {a / b:.2f}")
except ValueError:
    print("Digite apenas números.")
except ZeroDivisionError as e:
    print(f"Não é possível dividir por zero ({e}).")
