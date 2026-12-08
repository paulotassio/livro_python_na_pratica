# Python na prática — 12. Exceções e eventos
# Seção 12.4

def dividir(a, b):
    try:
        resultado = a / b
    except ZeroDivisionError:
        print("Divisão por zero!")
    else:
        print(f"Resultado: {resultado}")
    finally:
        print("Operação encerrada.")


dividir(10, 4)
dividir(10, 0)
