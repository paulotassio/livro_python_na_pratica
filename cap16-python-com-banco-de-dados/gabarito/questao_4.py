# Python na prática — 16. Python com banco de dados
# Gabarito, Questão 4

import csv
import sqlite3

# Cria o CSV de exemplo
with open("contatos.csv", "w", encoding="utf-8", newline="") as f:
    escritor = csv.writer(f, delimiter=";")
    escritor.writerow(["nome", "telefone", "cidade"])
    escritor.writerows([
        ["Ana", "85 99999-0001", "Fortaleza"],
        ["Bruno", "81 98888-0002", "Recife"],
        ["Carla", "85 97777-0003", "Fortaleza"],
        ["Davi", "84 96666-0004", "Natal"],
        ["Elisa", "85 95555-0005", "Fortaleza"],
    ])

conexao = sqlite3.connect("contatos.db")
with conexao:
    conexao.execute("""
        CREATE TABLE IF NOT EXISTS contatos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL, telefone TEXT, cidade TEXT
        )
    """)
    with open("contatos.csv", encoding="utf-8", newline="") as f:
        for linha in csv.DictReader(f, delimiter=";"):
            conexao.execute(
                "INSERT INTO contatos (nome, telefone, cidade) VALUES (?, ?, ?)",
                (linha["nome"], linha["telefone"], linha["cidade"]),
            )

consulta = """
    SELECT cidade, COUNT(*) FROM contatos
    GROUP BY cidade ORDER BY COUNT(*) DESC, cidade
"""
for cidade, total in conexao.execute(consulta):
    print(f"{cidade}: {total}")

conexao.close()
