# Python na prática — 15. Arquivos
# Seção 15.6

try:
    with open("clientes.txt", encoding="utf-8") as f:
        clientes = [linha.strip() for linha in f]
except FileNotFoundError:
    print("Arquivo de clientes não encontrado. Começando com a lista vazia.")
    clientes = []
except PermissionError:
    print("Sem permissão para ler o arquivo de clientes.")
    clientes = []

print(f"{len(clientes)} cliente(s) carregado(s).")
