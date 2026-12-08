# Python na prática — 17. RAD: desenvolvimento rápido de aplicações
# Gabarito, Questão 4
# Valores digitados no exemplo do livro: '1', 'Furadeira', 'Seu Raimundo', '1', 'Escada', 'Dona Socorro', '3', '1', '2', '0'

from datetime import date


def emprestar(emprestimos, ferramenta, pessoa):
    emprestimos.append({
        "ferramenta": ferramenta,
        "pessoa": pessoa,
        "data": date(2026, 12, 7).strftime("%d/%m/%Y"),   # real: date.today()
        "devolvida": False,
    })


def pendentes(emprestimos):
    return [e for e in emprestimos if not e["devolvida"]]


def listar(lista):
    for i, e in enumerate(lista, start=1):
        print(f"{i}. {e['ferramenta']} — {e['pessoa']} desde {e['data']}")


def devolver(emprestimos):
    abertos = pendentes(emprestimos)
    listar(abertos)
    try:
        numero = int(input("Número do empréstimo devolvido: "))
        abertos[numero - 1]["devolvida"] = True
        print("Devolução registrada.")
    except (ValueError, IndexError):
        print("Número inválido.")


def main():
    emprestimos = []
    while True:
        opcao = input("1-Emprestar 2-Pendentes 3-Devolver 0-Sair: ")
        if opcao == "1":
            emprestar(emprestimos, input("Ferramenta: "), input("Emprestada para: "))
        elif opcao == "2":
            listar(pendentes(emprestimos))
        elif opcao == "3":
            devolver(emprestimos)
        elif opcao == "0":
            break


if __name__ == "__main__":
    main()
