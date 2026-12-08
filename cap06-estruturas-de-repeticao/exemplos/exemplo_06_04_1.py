# Python na prática — 6. Estruturas de repetição
# Seção 6.4
# Valores digitados no exemplo do livro: '12', '-1', '8.5'

nota = float(input("Nota (0 a 10): "))
while nota < 0 or nota > 10:
    print("Nota inválida! Digite um valor entre 0 e 10.")
    nota = float(input("Nota (0 a 10): "))

print(f"Nota registrada: {nota}")
