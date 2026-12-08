# Python na prática — 10. Funções
# Seção 10.11

def fatorial(n):
    if n <= 1:          # caso base
        return 1
    return n * fatorial(n - 1)


print(fatorial(5))
