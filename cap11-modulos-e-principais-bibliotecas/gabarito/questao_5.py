# Python na prática — 11. Módulos e principais bibliotecas
# Gabarito, Questão 5
# Valores digitados no exemplo do livro: '7.5', '9', '6', '8.5', '10', '-1'

import statistics


def ler_notas():
    notas = []
    nota = float(input("Nota (negativa para encerrar): "))
    while nota >= 0:
        notas.append(nota)
        nota = float(input("Nota (negativa para encerrar): "))
    return notas


def main():
    notas = ler_notas()
    if not notas:
        print("Nenhuma nota informada.")
        return
    print(f"Média: {statistics.mean(notas):.2f}")
    print(f"Mediana: {statistics.median(notas)}")
    print(f"Maior: {max(notas)} | Menor: {min(notas)}")


if __name__ == "__main__":
    main()
