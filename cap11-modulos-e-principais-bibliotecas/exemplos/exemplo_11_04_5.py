# Python na prática — 11. Módulos e principais bibliotecas
# Seção 11.4

from pathlib import Path

pasta = Path("relatorios")
pasta.mkdir(exist_ok=True)           # cria a pasta, se não existir

arquivo = pasta / "janeiro.txt"      # monta o caminho
arquivo.write_text("Vendas: 150")

print(arquivo.exists())
print(arquivo.name, arquivo.suffix)
for item in pasta.iterdir():
    print("Encontrado:", item.name)
