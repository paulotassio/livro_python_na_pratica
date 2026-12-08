# Python na prática — 5. Estruturas de decisão
# Seção 5.3
# Valores digitados no exemplo do livro: '6.5'

nota = float(input("Nota final (0 a 10): "))

if nota >= 9:
    conceito = "A"
elif nota >= 7:
    conceito = "B"
elif nota >= 5:
    conceito = "C"
else:
    conceito = "D"

print(f"Conceito: {conceito}")
