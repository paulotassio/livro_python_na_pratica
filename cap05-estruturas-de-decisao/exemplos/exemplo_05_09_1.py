# Python na prática — 5. Estruturas de decisão
# Seção 5.9
# Valores digitados no exemplo do livro: '15', '/', '4'

a = float(input("Primeiro número: "))
operador = input("Operação (+, -, *, /): ")
b = float(input("Segundo número: "))

if operador == "+":
    resultado = a + b
elif operador == "-":
    resultado = a - b
elif operador == "*":
    resultado = a * b
elif operador == "/":
    if b != 0:
        resultado = a / b
    else:
        resultado = None
        print("Não é possível dividir por zero.")
else:
    resultado = None
    print("Operação inválida.")

if resultado is not None:
    print(f"Resultado: {resultado:.2f}")
