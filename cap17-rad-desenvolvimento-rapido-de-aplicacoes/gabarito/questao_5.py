# Python na prática — 17. RAD: desenvolvimento rápido de aplicações
# Gabarito, Questão 5

import sqlite3

conexao = sqlite3.connect("ferramentas.db")
conexao.execute("PRAGMA foreign_keys = ON")

with conexao:
    conexao.execute("""
        CREATE TABLE IF NOT EXISTS ferramentas (
            id     INTEGER PRIMARY KEY AUTOINCREMENT,
            nome   TEXT NOT NULL,
            estado TEXT NOT NULL DEFAULT 'bom'
        )
    """)
    conexao.execute("""
        CREATE TABLE IF NOT EXISTS emprestimos (
            id              INTEGER PRIMARY KEY AUTOINCREMENT,
            ferramenta_id   INTEGER NOT NULL REFERENCES ferramentas(id),
            pessoa          TEXT    NOT NULL,
            data_emprestimo TEXT    NOT NULL,
            data_devolucao  TEXT
        )
    """)
    conexao.executemany("INSERT INTO ferramentas (nome, estado) VALUES (?, ?)",
                        [("Furadeira", "bom"), ("Escada", "bom"),
                         ("Serrote", "gasto")])
    conexao.executemany(
        "INSERT INTO emprestimos (ferramenta_id, pessoa, data_emprestimo, "
        "data_devolucao) VALUES (?, ?, ?, ?)",
        [(1, "Seu Raimundo", "2026-12-01", "2026-12-03"),
         (2, "Dona Socorro", "2026-12-04", None),
         (3, "Tiago", "2026-12-06", None)],
    )

consulta = """
    SELECT f.nome, e.pessoa, e.data_emprestimo
    FROM emprestimos e
    JOIN ferramentas f ON f.id = e.ferramenta_id
    WHERE e.data_devolucao IS NULL
    ORDER BY e.data_emprestimo
"""
print("Emprestadas e não devolvidas:")
for nome, pessoa, data in conexao.execute(consulta):
    print(f"  {nome:<10} com {pessoa:<14} desde {data}")

conexao.close()
