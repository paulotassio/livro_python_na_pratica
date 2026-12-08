# Python na prática — 15. Arquivos
# Seção 15.9
# Execute antes: os exemplos anteriores deste capítulo, na ordem. Este exemplo usa arquivos ou tabelas criados antes.

from pathlib import Path
import os

Path("backup").mkdir(exist_ok=True)            # cria a pasta
os.rename("compras.txt", "backup/compras_antigas.txt")   # move/renomeia

print(Path("compras.txt").exists())
print(Path("backup/compras_antigas.txt").exists())

tamanho = Path("backup/compras_antigas.txt").stat().st_size
print(f"Tamanho: {tamanho} bytes")

for arquivo in sorted(Path(".").glob("*.csv")):    # arquivos .csv da pasta
    print("CSV encontrado:", arquivo.name)

os.remove("log.txt")                            # apaga um arquivo
print(Path("log.txt").exists())
