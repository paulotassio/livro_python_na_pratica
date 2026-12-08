# Python na prática — 15. Arquivos
# Seção 15.4
# Execute antes: exemplo_15_03_1.py. Este exemplo usa arquivos ou tabelas criados antes.

with open("compras.txt", encoding="utf-8") as arquivo:
    primeira = arquivo.readline()
    resto = arquivo.readlines()

print(repr(primeira))
print(resto)
