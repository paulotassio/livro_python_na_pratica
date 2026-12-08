# Python na prática — 6. Estruturas de repetição
# Seção 6.3
# Valores digitados no exemplo do livro: '35.50', '12', '8.90', '0'

total = 0
itens = 0

valor = float(input("Valor do item (0 para encerrar): "))
while valor != 0:
    total += valor
    itens += 1
    valor = float(input("Valor do item (0 para encerrar): "))

print(f"{itens} itens — Total: R$ {total:.2f}")
