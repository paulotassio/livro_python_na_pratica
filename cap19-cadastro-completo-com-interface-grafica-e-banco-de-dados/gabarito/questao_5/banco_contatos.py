# Python na prática — 19. Cadastro completo com interface gráfica e banco de dados
# Gabarito, Questão 5

import sqlite3


class BancoContatos:
    def __init__(self, arquivo="contatos.db"):
        self.conexao = sqlite3.connect(arquivo)
        self.conexao.row_factory = sqlite3.Row
        with self.conexao:
            self.conexao.execute("""
                CREATE TABLE IF NOT EXISTS contatos (
                    id       INTEGER PRIMARY KEY AUTOINCREMENT,
                    nome     TEXT NOT NULL,
                    telefone TEXT,
                    email    TEXT UNIQUE,
                    cidade   TEXT
                )
            """)

    def incluir(self, nome, telefone, email, cidade):
        with self.conexao:
            cursor = self.conexao.execute(
                "INSERT INTO contatos (nome, telefone, email, cidade) "
                "VALUES (?, ?, ?, ?)", (nome, telefone, email, cidade))
        return cursor.lastrowid

    def listar(self, filtro=""):
        return self.conexao.execute(
            "SELECT * FROM contatos WHERE nome LIKE ? ORDER BY nome",
            (f"%{filtro}%",)).fetchall()

    def buscar(self, id_contato):
        return self.conexao.execute(
            "SELECT * FROM contatos WHERE id = ?", (id_contato,)).fetchone()

    def alterar(self, id_contato, nome, telefone, email, cidade):
        with self.conexao:
            cursor = self.conexao.execute(
                "UPDATE contatos SET nome = ?, telefone = ?, email = ?, cidade = ? "
                "WHERE id = ?", (nome, telefone, email, cidade, id_contato))
        return cursor.rowcount > 0

    def excluir(self, id_contato):
        with self.conexao:
            cursor = self.conexao.execute(
                "DELETE FROM contatos WHERE id = ?", (id_contato,))
        return cursor.rowcount > 0

    def fechar(self):
        self.conexao.close()
