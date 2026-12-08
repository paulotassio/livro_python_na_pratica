# Python na prática — 15. Arquivos
# Seção 15.3

compras = ["arroz", "feijão", "café", "açúcar"]

with open("compras.txt", "w", encoding="utf-8") as arquivo:
    for item in compras:
        arquivo.write(f"{item}\n")

print("Lista gravada.")
