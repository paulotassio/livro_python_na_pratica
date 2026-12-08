# Python na prática — 16. Python com banco de dados
# Seção 16.8
# Execute antes: os exemplos 16_03 a 16_07. Este exemplo usa arquivos ou tabelas criados antes.

import sqlite3

conexao = sqlite3.connect("loja.db")
conexao.execute("PRAGMA foreign_keys = ON")

with conexao:
    conexao.execute("""
        CREATE TABLE IF NOT EXISTS vendas (
            id         INTEGER PRIMARY KEY AUTOINCREMENT,
            produto_id INTEGER NOT NULL REFERENCES produtos(id),
            quantidade INTEGER NOT NULL,
            data       TEXT    NOT NULL
        )
    """)
    conexao.executemany(
        "INSERT INTO vendas (produto_id, quantidade, data) VALUES (?, ?, ?)",
        [(1, 3, "2026-12-01"), (2, 10, "2026-12-01"), (1, 2, "2026-12-02")],
    )

cursor = conexao.execute("""
    SELECT v.data, p.nome, v.quantidade, v.quantidade * p.preco AS total
    FROM vendas v
    JOIN produtos p ON p.id = v.produto_id
    ORDER BY v.data, p.nome
""")
for data, nome, qtd, total in cursor:
    print(f"{data}  {nome:<8} {qtd:3}  R$ {total:7.2f}")

try:
    with conexao:
        conexao.execute("INSERT INTO vendas (produto_id, quantidade, data) "
                        "VALUES (?, ?, ?)", (99, 1, "2026-12-03"))
except sqlite3.IntegrityError as e:
    print("Venda recusada:", e)

conexao.close()
