# Python na prática — 16. Python com banco de dados
# Gabarito, Questão 5

import sqlite3


class BancoTarefas:
    def __init__(self, arquivo="tarefas.db"):
        self.conexao = sqlite3.connect(arquivo)
        with self.conexao:
            self.conexao.execute("""
                CREATE TABLE IF NOT EXISTS tarefas (
                    id        INTEGER PRIMARY KEY AUTOINCREMENT,
                    descricao TEXT    NOT NULL,
                    concluida INTEGER NOT NULL DEFAULT 0,
                    prazo     TEXT    NOT NULL
                )
            """)

    def incluir(self, descricao, prazo):
        with self.conexao:
            cursor = self.conexao.execute(
                "INSERT INTO tarefas (descricao, prazo) VALUES (?, ?)",
                (descricao, prazo),
            )
        return cursor.lastrowid

    def listar_pendentes(self):
        return self.conexao.execute(
            "SELECT id, descricao, prazo FROM tarefas "
            "WHERE concluida = 0 ORDER BY prazo"
        ).fetchall()

    def concluir(self, id_tarefa):
        with self.conexao:
            cursor = self.conexao.execute(
                "UPDATE tarefas SET concluida = 1 WHERE id = ?", (id_tarefa,))
        return cursor.rowcount > 0

    def excluir(self, id_tarefa):
        with self.conexao:
            cursor = self.conexao.execute(
                "DELETE FROM tarefas WHERE id = ?", (id_tarefa,))
        return cursor.rowcount > 0

    def fechar(self):
        self.conexao.close()
