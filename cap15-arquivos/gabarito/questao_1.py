# Python na prática — 15. Arquivos
# Gabarito, Questão 1
# Valores digitados no exemplo do livro: 'Paulo', 'Ester', 'Daniel', ''

with open("nomes.txt", "w", encoding="utf-8") as f:
    while True:
        nome = input("Nome (Enter para terminar): ").strip()
        if not nome:
            break
        f.write(f"{nome}\n")

with open("nomes.txt", encoding="utf-8") as f:
    nomes = [linha.strip() for linha in f]

for nome in sorted(nomes, key=str.lower):
    print(nome)
print(f"Total: {len(nomes)}")
