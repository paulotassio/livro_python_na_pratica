# Python na prática — 12. Exceções e eventos
# Seção 12.2
# Valores digitados no exemplo do livro: '1,75', 'abc', '1.75'

while True:
    try:
        altura = float(input("Altura (m): "))
        break
    except ValueError:
        print("Valor inválido. Use ponto para as casas decimais, como em 1.75.")

print(f"Altura registrada: {altura:.2f} m")
