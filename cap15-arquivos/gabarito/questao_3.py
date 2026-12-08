# Python na prática — 15. Arquivos
# Gabarito, Questão 3

with open("tabuadas.txt", "w", encoding="utf-8") as f:
    for numero in range(1, 11):
        f.write(f"Tabuada do {numero}\n")
        for i in range(1, 11):
            f.write(f"{numero} x {i:2} = {numero * i:3}\n")
        f.write("\n")

with open("tabuadas.txt", encoding="utf-8") as f:
    linhas = f.readlines()
print(f"Arquivo gerado com {len(linhas)} linhas.")
print("".join(linhas[24:30]), end="")
