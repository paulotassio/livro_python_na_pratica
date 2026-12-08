# Python na prática — 15. Arquivos
# Seção 15.2
# Execute antes: exemplo_15_02_1.py. Este exemplo usa arquivos ou tabelas criados antes.

with open("saudacao.txt", "r", encoding="utf-8") as arquivo:
    conteudo = arquivo.read()

print(conteudo.upper())
