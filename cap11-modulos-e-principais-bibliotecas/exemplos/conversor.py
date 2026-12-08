# Python na prática — 11. Módulos e principais bibliotecas
# Seção 11.3

def celsius_para_fahrenheit(c):
    return c * 9 / 5 + 32


if __name__ == "__main__":
    # Só executa quando este arquivo é rodado diretamente,
    # e não quando ele é importado por outro programa.
    print(celsius_para_fahrenheit(100))
