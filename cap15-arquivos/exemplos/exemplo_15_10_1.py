# Python na prática — 15. Arquivos
# Seção 15.10
# Valores digitados no exemplo do livro: '1', 'Estudar o capítulo 15', '1', 'Fazer os exercícios', '3', '1', '2', '0'

import json

ARQUIVO = "tarefas.json"


def carregar():
    try:
        with open(ARQUIVO, encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return []


def salvar(tarefas):
    with open(ARQUIVO, "w", encoding="utf-8") as f:
        json.dump(tarefas, f, ensure_ascii=False, indent=2)


def listar(tarefas):
    if not tarefas:
        print("Nenhuma tarefa cadastrada.")
    for i, t in enumerate(tarefas, start=1):
        marca = "x" if t["feita"] else " "
        print(f"{i}. [{marca}] {t['descricao']}")


def main():
    tarefas = carregar()
    while True:
        print("\n1-Nova  2-Listar  3-Concluir  0-Sair")
        opcao = input("Opção: ")
        if opcao == "1":
            descricao = input("Descrição: ").strip()
            tarefas.append({"descricao": descricao, "feita": False})
            salvar(tarefas)
        elif opcao == "2":
            listar(tarefas)
        elif opcao == "3":
            try:
                numero = int(input("Número da tarefa: "))
                tarefas[numero - 1]["feita"] = True
                salvar(tarefas)
            except (ValueError, IndexError):
                print("Número inválido.")
        elif opcao == "0":
            break


if __name__ == "__main__":
    main()
