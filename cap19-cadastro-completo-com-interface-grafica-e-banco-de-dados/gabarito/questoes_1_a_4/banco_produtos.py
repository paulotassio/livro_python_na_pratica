"""Acesso aos dados da tabela de produtos."""
import sqlite3


class BancoProdutos:
    def __init__(self, arquivo="estoque.db"):
        self.conexao = sqlite3.connect(arquivo)
        self.conexao.row_factory = sqlite3.Row
        self.criar_tabela()

    def criar_tabela(self):
        with self.conexao:
            self.conexao.execute("""
                CREATE TABLE IF NOT EXISTS produtos (
                    id      INTEGER PRIMARY KEY AUTOINCREMENT,
                    nome    TEXT    NOT NULL UNIQUE,
                    preco   REAL    NOT NULL CHECK (preco >= 0),
                    estoque INTEGER NOT NULL DEFAULT 0 CHECK (estoque >= 0)
                )
            """)

    def incluir(self, nome, preco, estoque):
        with self.conexao:
            cursor = self.conexao.execute(
                "INSERT INTO produtos (nome, preco, estoque) VALUES (?, ?, ?)",
                (nome, preco, estoque),
            )
        return cursor.lastrowid

    CAMPOS_ORDENAVEIS = ("id", "nome", "preco", "estoque")

    def listar(self, filtro="", ordem="nome"):
        if ordem not in self.CAMPOS_ORDENAVEIS:
            ordem = "nome"
        return self.conexao.execute(
            f"SELECT * FROM produtos WHERE nome LIKE ? ORDER BY {ordem}",
            (f"%{filtro}%",),
        ).fetchall()

    def buscar(self, id_produto):
        return self.conexao.execute(
            "SELECT * FROM produtos WHERE id = ?", (id_produto,)
        ).fetchone()

    def alterar(self, id_produto, nome, preco, estoque):
        with self.conexao:
            cursor = self.conexao.execute(
                "UPDATE produtos SET nome = ?, preco = ?, estoque = ? WHERE id = ?",
                (nome, preco, estoque, id_produto),
            )
        return cursor.rowcount > 0

    def excluir(self, id_produto):
        with self.conexao:
            cursor = self.conexao.execute(
                "DELETE FROM produtos WHERE id = ?", (id_produto,)
            )
        return cursor.rowcount > 0

    def fechar(self):
        self.conexao.close()
