# Python na prática — 6. Estruturas de repetição
# Seção 6.6

soma = 0
for n in range(1, 11):
    if n % 3 == 0:
        continue
    soma += n
print(f"Soma: {soma}")
