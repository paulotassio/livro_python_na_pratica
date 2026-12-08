# Python na prática — 15. Arquivos
# Gabarito, Questão 5
# Valores digitados no exemplo do livro: '1', 'Grampeador', '32.5', '10', '1', 'Clips (caixa)', '6.9', '25', '2', '0'

import json

ARQUIVO = "produtos.json"


def carregar():
    try:
        with open(ARQUIVO, encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return []


def salvar(produtos):
    with open(ARQUIVO, "w", encoding="utf-8") as f:
        json.dump(produtos, f, ensure_ascii=False, indent=2)


def cadastrar(produtos):
    try:
        nome = input("Nome: ").strip()
        preco = float(input("Preço: "))
        quantidade = int(input("Quantidade: "))
    except ValueError:
        print("Dados inválidos. Produto não cadastrado.")
        return
    produtos.append({"nome": nome, "preco": preco, "quantidade": quantidade})
    salvar(produtos)


def listar(produtos):
    total = 0
    for p in produtos:
        valor = p["preco"] * p["quantidade"]
        total += valor
        print(f"{p['nome']:<15} {p['quantidade']:>4} x {p['preco']:>7.2f} = {valor:>8.2f}")
    print(f"Valor total do estoque: R$ {total:.2f}")


def main():
    produtos = carregar()
    while True:
        opcao = input("1-Cadastrar  2-Listar  0-Sair: ")
        if opcao == "1":
            cadastrar(produtos)
        elif opcao == "2":
            listar(produtos)
        elif opcao == "0":
            break


if __name__ == "__main__":
    main()
