# Python na prática — 10. Funções
# Gabarito, Questão 2

def eh_primo(n):
    if n < 2:
        return False
    for divisor in range(2, n):
        if n % divisor == 0:
            return False
    return True


primos = [n for n in range(1, 51) if eh_primo(n)]
print(primos)
