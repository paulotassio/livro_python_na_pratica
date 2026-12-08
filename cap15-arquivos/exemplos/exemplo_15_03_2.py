# Python na prática — 15. Arquivos
# Seção 15.3

from datetime import datetime

def registrar(mensagem):
    momento = datetime(2026, 12, 7, 9, 15).strftime("%d/%m/%Y %H:%M")
    with open("log.txt", "a", encoding="utf-8") as log:
        log.write(f"{momento} — {mensagem}\n")


registrar("Sistema iniciado")
registrar("Usuário ana entrou")

with open("log.txt", encoding="utf-8") as log:
    print(log.read(), end="")
