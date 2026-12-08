# Python na prática — 6. Estruturas de repetição
# Seção 6.2
# Valores digitados no exemplo do livro: '8', '6.5', '9', '7.5'

soma = 0          # acumulador
quantidade = 0    # contador

while quantidade < 4:
    nota = float(input(f"Nota {quantidade + 1}: "))
    soma += nota
    quantidade += 1

media = soma / quantidade
print(f"Média das {quantidade} notas: {media:.2f}")
