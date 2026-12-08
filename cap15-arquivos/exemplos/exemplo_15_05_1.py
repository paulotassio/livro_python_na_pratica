# Python na prática — 15. Arquivos
# Seção 15.5
# Execute antes: exemplo_15_03_1.py. Este exemplo usa arquivos ou tabelas criados antes.

with open("compras.txt", encoding="utf-8") as arquivo:
    for numero, linha in enumerate(arquivo, start=1):
        print(f"{numero}. {linha.strip()}")
