# Python na prática — 10. Funções
# Seção 10.12
# Valores digitados no exemplo do livro: 'Ana', '11', '9', '7.5', '8'

def ler_nota(mensagem):
    """Lê uma nota e repete a pergunta até que ela esteja entre 0 e 10."""
    nota = float(input(mensagem))
    while not 0 <= nota <= 10:
        print("A nota deve estar entre 0 e 10.")
        nota = float(input(mensagem))
    return nota


def calcular_media(notas):
    return sum(notas) / len(notas)


def situacao(media):
    if media >= 7:
        return "Aprovado"
    elif media >= 5:
        return "Recuperação"
    return "Reprovado"


def main():
    nome = input("Aluno: ")
    notas = []
    for i in range(1, 4):
        notas.append(ler_nota(f"Nota {i}: "))
    media = calcular_media(notas)
    print(f"{nome}: média {media:.2f} — {situacao(media)}")


main()
