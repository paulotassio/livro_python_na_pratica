# Python na prática — 10. Funções
# Seção 10.6

taxa = 0.05   # variável global

def calcular_juros(valor):
    return valor * taxa      # lê a variável global

def mudar_taxa():
    taxa = 0.10              # cria uma variável LOCAL com o mesmo nome
    print(f"Dentro da função: {taxa}")


print(calcular_juros(1000))
mudar_taxa()
print(f"Fora da função: {taxa}")
