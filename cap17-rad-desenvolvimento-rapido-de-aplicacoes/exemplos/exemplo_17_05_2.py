# Python na prática — 17. RAD: desenvolvimento rápido de aplicações
# Seção 17.5
# Valores digitados no exemplo do livro: '1', 'Marta', '85 99999-1234', '1', 'Lázaro', '85 98888-4321', '3', 'mar', '2', '0'

import csv
from datetime import date

ARQUIVO = "visitantes.csv"


def carregar():
    try:
        with open(ARQUIVO, encoding="utf-8", newline="") as f:
            return list(csv.reader(f, delimiter=";"))
    except FileNotFoundError:
        return []


def registrar(visitantes, nome, telefone):
    data = date(2026, 12, 6).strftime("%d/%m/%Y")   # no sistema real: date.today()
    visitantes.append([data, nome, telefone])
    with open(ARQUIVO, "w", encoding="utf-8", newline="") as f:
        csv.writer(f, delimiter=";").writerows(visitantes)


def mostrar(lista):
    for data, nome, telefone in lista:
        print(f"{data}  {nome:<10} {telefone}")
    print(f"Total: {len(lista)} visitante(s)")


def main():
    visitantes = carregar()
    while True:
        opcao = input("1-Registrar 2-Listar 3-Pesquisar 0-Sair: ")
        if opcao == "1":
            registrar(visitantes, input("Nome: ").strip(), input("Telefone: ").strip())
        elif opcao == "2":
            mostrar(visitantes)
        elif opcao == "3":
            trecho = input("Parte do nome: ").lower()
            mostrar([v for v in visitantes if trecho in v[1].lower()])
        elif opcao == "0":
            break


if __name__ == "__main__":
    main()
