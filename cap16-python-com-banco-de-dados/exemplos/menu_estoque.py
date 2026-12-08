# Python na prática — 16. Python com banco de dados
# Seção 16.9
# Valores digitados no exemplo do livro: '1', 'Pendrive 64 GB', '49.90', '12', '1', 'Pendrive 64 GB', '45', '3', '1', 'HD externo 1 TB', '389.00', '4', '2', '3', '1', '2', '0'

import sqlite3
from banco_produtos import BancoProdutos


def ler_dados():
    nome = input("Nome: ").strip()
    preco = float(input("Preço: "))
    estoque = int(input("Estoque: "))
    return nome, preco, estoque


def mostrar(produtos):
    for p in produtos:
        print(f"{p['id']:3} {p['nome']:<18} R$ {p['preco']:8.2f} {p['estoque']:5}")


def main():
    bd = BancoProdutos()
    while True:
        opcao = input("\n1-Incluir 2-Listar 3-Excluir 0-Sair: ")
        try:
            if opcao == "1":
                novo_id = bd.incluir(*ler_dados())
                print(f"Produto incluído com o código {novo_id}.")
            elif opcao == "2":
                mostrar(bd.listar())
            elif opcao == "3":
                if bd.excluir(int(input("Código: "))):
                    print("Produto excluído.")
                else:
                    print("Código não encontrado.")
            elif opcao == "0":
                break
        except ValueError:
            print("Valor inválido.")
        except sqlite3.IntegrityError:
            print("Já existe um produto com esse nome ou os valores são inválidos.")
    bd.fechar()


if __name__ == "__main__":
    main()
