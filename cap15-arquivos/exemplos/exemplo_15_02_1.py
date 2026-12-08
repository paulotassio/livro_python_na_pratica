# Python na prática — 15. Arquivos
# Seção 15.2

arquivo = open("saudacao.txt", "w", encoding="utf-8")
arquivo.write("Olá, arquivo!\n")
arquivo.write("Segunda linha.\n")
arquivo.close()

arquivo = open("saudacao.txt", "r", encoding="utf-8")
conteudo = arquivo.read()
arquivo.close()

print(conteudo)
