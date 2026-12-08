# Python na prática — 15. Arquivos
# Gabarito, Questão 2
# Valores digitados no exemplo do livro: 'nomes.txt'

nome_arquivo = input("Nome do arquivo: ")

try:
    with open(nome_arquivo, encoding="utf-8") as f:
        texto = f.read()
except FileNotFoundError:
    print("Arquivo não encontrado.")
else:
    linhas = texto.splitlines()
    print(f"Linhas: {len(linhas)}")
    print(f"Palavras: {len(texto.split())}")
    print(f"Caracteres: {len(texto)}")
