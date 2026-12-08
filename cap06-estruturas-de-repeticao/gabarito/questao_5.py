# Python na prática — 6. Estruturas de repetição
# Gabarito, Questão 5
# Valores digitados no exemplo do livro: '30'

limite = int(input("Número: "))

# Verifica se o número digitado é primo
primo = limite > 1
for divisor in range(2, limite):
    if limite % divisor == 0:
        primo = False
        break

if primo:
    print(f"{limite} é primo.")
else:
    print(f"{limite} não é primo.")

# Mostra todos os primos de 2 até o número
print(f"Primos até {limite}:", end=" ")
for n in range(2, limite + 1):
    eh_primo = True
    for divisor in range(2, n):
        if n % divisor == 0:
            eh_primo = False
            break
    if eh_primo:
        print(n, end=" ")
print()
