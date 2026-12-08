# Python na prática — 15. Arquivos
# Seção 15.8

import json

agenda = [
    {"nome": "Ana", "telefone": "85 99999-1111", "aniversario": "12/03"},
    {"nome": "José", "telefone": "85 98888-2222", "aniversario": "25/10"},
]

with open("agenda.json", "w", encoding="utf-8") as f:
    json.dump(agenda, f, ensure_ascii=False, indent=4)

with open("agenda.json", encoding="utf-8") as f:
    dados = json.load(f)

print(type(dados), len(dados))
print(dados[1]["nome"], dados[1]["telefone"])
