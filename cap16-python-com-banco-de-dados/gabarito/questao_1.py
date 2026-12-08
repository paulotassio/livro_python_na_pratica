# Python na prática — 16. Python com banco de dados
# Gabarito, Questão 1

import sqlite3

conexao = sqlite3.connect("escola.db")
with conexao:
    conexao.execute("""
        CREATE TABLE IF NOT EXISTS alunos (
            id    INTEGER PRIMARY KEY AUTOINCREMENT,
            nome  TEXT NOT NULL,
            email TEXT UNIQUE,
            nota  REAL CHECK (nota BETWEEN 0 AND 10)
        )
    """)
    conexao.executemany(
        "INSERT INTO alunos (nome, email, nota) VALUES (?, ?, ?)",
        [
            ("Marcos", "marcos@escola.com", 8.5),
            ("Beatriz", "bia@escola.com", 9.5),
            ("Lucas", "lucas@escola.com", 2.5),
            ("Ana", "ana@escola.com", 7.0),
            ("Rebeca", "rebeca@escola.com", 5.5),
        ],
    )

for id_, nome, email, nota in conexao.execute("SELECT * FROM alunos ORDER BY nome"):
    print(f"{id_} {nome:<8} {email:<20} {nota:4.1f}")

conexao.close()
