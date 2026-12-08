"""Módulo de dados do sistema da biblioteca comunitária."""
import sqlite3
from datetime import date, timedelta

PRAZO_DIAS = 14
LIMITE_POR_LEITOR = 3


class BancoBiblioteca:
    def __init__(self, arquivo="biblioteca.db"):
        self.conexao = sqlite3.connect(arquivo)
        self.conexao.row_factory = sqlite3.Row
        self.conexao.execute("PRAGMA foreign_keys = ON")
        self._criar_tabelas()

    def _criar_tabelas(self):
        with self.conexao:
            self.conexao.executescript("""
                CREATE TABLE IF NOT EXISTS livros (
                    id     INTEGER PRIMARY KEY AUTOINCREMENT,
                    titulo TEXT    NOT NULL,
                    autor  TEXT    NOT NULL,
                    ano    INTEGER
                );
                CREATE TABLE IF NOT EXISTS leitores (
                    id       INTEGER PRIMARY KEY AUTOINCREMENT,
                    nome     TEXT NOT NULL,
                    telefone TEXT NOT NULL UNIQUE
                );
                CREATE TABLE IF NOT EXISTS emprestimos (
                    id         INTEGER PRIMARY KEY AUTOINCREMENT,
                    livro_id   INTEGER NOT NULL REFERENCES livros(id),
                    leitor_id  INTEGER NOT NULL REFERENCES leitores(id),
                    data_saida TEXT    NOT NULL,
                    prazo      TEXT    NOT NULL,
                    devolucao  TEXT
                );
            """)

    # ---------- Métodos auxiliares ----------

    def _executar(self, sql, parametros=()):
        with self.conexao:
            return self.conexao.execute(sql, parametros)

    def _consultar(self, sql, parametros=()):
        return self.conexao.execute(sql, parametros).fetchall()

    # ---------- Livros ----------

    def incluir_livro(self, titulo, autor, ano):
        return self._executar(
            "INSERT INTO livros (titulo, autor, ano) VALUES (?, ?, ?)",
            (titulo, autor, ano)).lastrowid

    def listar_livros(self, filtro=""):
        return self._consultar(
            "SELECT * FROM livros WHERE titulo LIKE ? OR autor LIKE ? "
            "ORDER BY titulo", (f"%{filtro}%", f"%{filtro}%"))

    def buscar_livro(self, id_livro):
        return self.conexao.execute(
            "SELECT * FROM livros WHERE id = ?", (id_livro,)).fetchone()

    def alterar_livro(self, id_livro, titulo, autor, ano):
        self._executar("UPDATE livros SET titulo = ?, autor = ?, ano = ? WHERE id = ?",
                       (titulo, autor, ano, id_livro))

    def excluir_livro(self, id_livro):
        self._executar("DELETE FROM livros WHERE id = ?", (id_livro,))

    # ---------- Leitores ----------

    def incluir_leitor(self, nome, telefone):
        return self._executar(
            "INSERT INTO leitores (nome, telefone) VALUES (?, ?)",
            (nome, telefone)).lastrowid

    def listar_leitores(self, filtro=""):
        return self._consultar(
            "SELECT * FROM leitores WHERE nome LIKE ? ORDER BY nome", (f"%{filtro}%",))

    def buscar_leitor(self, id_leitor):
        return self.conexao.execute(
            "SELECT * FROM leitores WHERE id = ?", (id_leitor,)).fetchone()

    def alterar_leitor(self, id_leitor, nome, telefone):
        self._executar("UPDATE leitores SET nome = ?, telefone = ? WHERE id = ?",
                       (nome, telefone, id_leitor))

    def excluir_leitor(self, id_leitor):
        self._executar("DELETE FROM leitores WHERE id = ?", (id_leitor,))

    # ---------- Empréstimos ----------

    def livros_disponiveis(self):
        return self._consultar("""
            SELECT id, titulo FROM livros
            WHERE id NOT IN (SELECT livro_id FROM emprestimos
                             WHERE devolucao IS NULL)
            ORDER BY titulo
        """)

    def emprestar(self, id_livro, id_leitor, hoje=None):
        hoje = hoje or date.today()
        disponiveis = [livro["id"] for livro in self.livros_disponiveis()]
        if id_livro not in disponiveis:
            raise ValueError("Este livro não está disponível.")
        abertos = self.conexao.execute(
            "SELECT COUNT(*) FROM emprestimos "
            "WHERE leitor_id = ? AND devolucao IS NULL", (id_leitor,)).fetchone()[0]
        if abertos >= LIMITE_POR_LEITOR:
            raise ValueError(f"Este leitor já tem {LIMITE_POR_LEITOR} livros emprestados.")
        prazo = hoje + timedelta(days=PRAZO_DIAS)
        return self._executar(
            "INSERT INTO emprestimos (livro_id, leitor_id, data_saida, prazo) "
            "VALUES (?, ?, ?, ?)",
            (id_livro, id_leitor, hoje.isoformat(), prazo.isoformat())).lastrowid

    def devolver(self, id_emprestimo, hoje=None):
        hoje = hoje or date.today()
        cursor = self._executar(
            "UPDATE emprestimos SET devolucao = ? WHERE id = ? AND devolucao IS NULL",
            (hoje.isoformat(), id_emprestimo))
        return cursor.rowcount > 0

    def emprestimos_abertos(self):
        return self._consultar("""
            SELECT e.id, l.titulo, r.nome, e.data_saida, e.prazo
            FROM emprestimos e
            JOIN livros l   ON l.id = e.livro_id
            JOIN leitores r ON r.id = e.leitor_id
            WHERE e.devolucao IS NULL
            ORDER BY e.prazo
        """)

    # ---------- Próximos ciclos ----------

    def renovar(self, id_emprestimo, hoje=None):
        hoje = hoje or date.today()
        emprestimo = self.conexao.execute(
            "SELECT prazo FROM emprestimos WHERE id = ? AND devolucao IS NULL",
            (id_emprestimo,)).fetchone()
        if emprestimo is None:
            raise ValueError("Empréstimo não encontrado ou já devolvido.")
        prazo_atual = date.fromisoformat(emprestimo["prazo"])
        if prazo_atual < hoje:
            raise ValueError("Empréstimos atrasados não podem ser renovados.")
        novo_prazo = prazo_atual + timedelta(days=PRAZO_DIAS)
        self._executar("UPDATE emprestimos SET prazo = ? WHERE id = ?",
                       (novo_prazo.isoformat(), id_emprestimo))
        return novo_prazo

    def historico_leitor(self, id_leitor):
        return self._consultar("""
            SELECT l.titulo, e.data_saida, e.prazo, e.devolucao
            FROM emprestimos e
            JOIN livros l ON l.id = e.livro_id
            WHERE e.leitor_id = ?
            ORDER BY e.data_saida DESC, e.id DESC
        """, (id_leitor,))

    def mais_emprestados(self, limite=5):
        return self._consultar("""
            SELECT l.titulo, COUNT(*) AS vezes
            FROM emprestimos e
            JOIN livros l ON l.id = e.livro_id
            GROUP BY l.id
            ORDER BY vezes DESC, l.titulo
            LIMIT ?
        """, (limite,))

    def atrasados(self, hoje=None):
        hoje = hoje or date.today()
        return self._consultar("""
            SELECT l.titulo, r.nome, r.telefone, e.prazo
            FROM emprestimos e
            JOIN livros l   ON l.id = e.livro_id
            JOIN leitores r ON r.id = e.leitor_id
            WHERE e.devolucao IS NULL AND e.prazo < ?
            ORDER BY e.prazo
        """, (hoje.isoformat(),))

    def fechar(self):
        self.conexao.close()
