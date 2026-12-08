"""Sistema da biblioteca comunitária: interface gráfica."""
import sqlite3
import tkinter as tk
from datetime import date
from tkinter import ttk, messagebox

from banco_biblioteca import BancoBiblioteca


def data_br(texto_iso):
    """Converte '2026-12-07' em '07/12/2026'."""
    return date.fromisoformat(texto_iso).strftime("%d/%m/%Y")


class AbaCadastro(ttk.Frame):
    """Aba genérica de cadastro: formulário, botões, pesquisa e tabela."""

    def __init__(self, pai, campos, validar, incluir, listar, buscar,
                 alterar, excluir):
        super().__init__(pai, padding=10)
        self.campos = campos            # lista de (nome_do_campo, título)
        self.validar = validar          # função que valida e devolve os valores
        self.incluir = incluir          # funções do módulo de dados
        self.listar = listar
        self.buscar = buscar
        self.alterar = alterar
        self.excluir_registro = excluir

        self.id_atual = None
        self.valores = {nome: tk.StringVar() for nome, _ in campos}
        self.pesquisa = tk.StringVar()

        self._criar_formulario()
        self._criar_botoes()
        self._criar_tabela()
        self.atualizar()

    def _criar_formulario(self):
        form = ttk.Frame(self)
        form.pack(fill=tk.X)
        for linha, (nome, titulo) in enumerate(self.campos):
            ttk.Label(form, text=f"{titulo}:").grid(row=linha, column=0,
                                                   sticky=tk.W, padx=(0, 5), pady=2)
            ttk.Entry(form, textvariable=self.valores[nome]).grid(
                row=linha, column=1, sticky=tk.EW, pady=2)
        form.columnconfigure(1, weight=1)

    def _criar_botoes(self):
        barra = ttk.Frame(self)
        barra.pack(fill=tk.X, pady=8)
        ttk.Button(barra, text="Novo", command=self.limpar).pack(side=tk.LEFT)
        ttk.Button(barra, text="Salvar", command=self.salvar).pack(side=tk.LEFT, padx=5)
        ttk.Button(barra, text="Excluir", command=self.excluir).pack(side=tk.LEFT)
        busca = ttk.Entry(barra, textvariable=self.pesquisa, width=25)
        busca.pack(side=tk.RIGHT)
        busca.bind("<KeyRelease>", lambda evento: self.atualizar())
        ttk.Label(barra, text="Pesquisar:").pack(side=tk.RIGHT, padx=5)

    def _criar_tabela(self):
        colunas = ["id"] + [nome for nome, _ in self.campos]
        self.tabela = ttk.Treeview(self, columns=colunas, show="headings",
                                   selectmode="browse", height=10)
        self.tabela.heading("id", text="Código")
        self.tabela.column("id", width=60, anchor=tk.CENTER)
        for nome, titulo in self.campos:
            self.tabela.heading(nome, text=titulo)
        self.tabela.pack(fill=tk.BOTH, expand=True)
        self.tabela.bind("<<TreeviewSelect>>", self.carregar_selecionado)

    def atualizar(self):
        self.tabela.delete(*self.tabela.get_children())
        for registro in self.listar(self.pesquisa.get().strip()):
            valores = [registro["id"]] + [
                "" if registro[nome] is None else registro[nome]
                for nome, _ in self.campos]
            self.tabela.insert("", tk.END, iid=registro["id"], values=valores)

    def carregar_selecionado(self, evento=None):
        selecao = self.tabela.selection()
        if not selecao:
            return
        registro = self.buscar(int(selecao[0]))
        self.id_atual = registro["id"]
        for nome, var in self.valores.items():
            var.set("" if registro[nome] is None else registro[nome])

    def salvar(self):
        dados = {nome: var.get().strip() for nome, var in self.valores.items()}
        try:
            valores = self.validar(dados)
            if self.id_atual is None:
                self.incluir(*valores)
            else:
                self.alterar(self.id_atual, *valores)
        except ValueError as erro:
            messagebox.showwarning("Dados inválidos", str(erro))
            return
        except sqlite3.IntegrityError:
            messagebox.showerror("Erro", "Registro duplicado ou inválido.")
            return
        self.limpar()
        self.atualizar()

    def excluir(self):
        if self.id_atual is None:
            return
        if not messagebox.askyesno("Excluir", "Excluir o registro selecionado?"):
            return
        try:
            self.excluir_registro(self.id_atual)
        except sqlite3.IntegrityError:
            messagebox.showerror("Exclusão não permitida",
                                 "Este registro tem empréstimos no histórico.")
            return
        self.limpar()
        self.atualizar()

    def limpar(self):
        self.id_atual = None
        for var in self.valores.values():
            var.set("")
        if self.tabela.selection():
            self.tabela.selection_remove(*self.tabela.selection())


def validar_livro(dados):
    if not dados["titulo"] or not dados["autor"]:
        raise ValueError("Título e autor são obrigatórios.")
    ano = None
    if dados["ano"]:
        if not dados["ano"].isdigit():
            raise ValueError("O ano deve conter apenas números.")
        ano = int(dados["ano"])
    return dados["titulo"], dados["autor"], ano


def validar_leitor(dados):
    if not dados["nome"] or not dados["telefone"]:
        raise ValueError("Nome e telefone são obrigatórios.")
    return dados["nome"], dados["telefone"]


class AbaEmprestimos(ttk.Frame):
    def __init__(self, pai, bd):
        super().__init__(pai, padding=10)
        self.bd = bd
        self.livros = {}       # texto mostrado na lista -> id do livro
        self.leitores = {}     # texto mostrado na lista -> id do leitor
        self.livro = tk.StringVar()
        self.leitor = tk.StringVar()

        form = ttk.LabelFrame(self, text="Novo empréstimo", padding=10)
        form.pack(fill=tk.X)
        ttk.Label(form, text="Livro:").grid(row=0, column=0, sticky=tk.W)
        self.combo_livro = ttk.Combobox(form, textvariable=self.livro,
                                        state="readonly", width=40)
        self.combo_livro.grid(row=0, column=1, sticky=tk.EW, pady=2)
        ttk.Label(form, text="Leitor:").grid(row=1, column=0, sticky=tk.W)
        self.combo_leitor = ttk.Combobox(form, textvariable=self.leitor,
                                         state="readonly", width=40)
        self.combo_leitor.grid(row=1, column=1, sticky=tk.EW, pady=2)
        ttk.Button(form, text="Emprestar", command=self.emprestar).grid(
            row=0, column=2, rowspan=2, padx=(10, 0))
        form.columnconfigure(1, weight=1)

        colunas = ("titulo", "leitor", "saida", "prazo")
        self.tabela = ttk.Treeview(self, columns=colunas, show="headings",
                                   selectmode="browse", height=10)
        for coluna, titulo in zip(colunas, ("Livro", "Leitor", "Saída", "Prazo")):
            self.tabela.heading(coluna, text=titulo)
        self.tabela.column("saida", width=90, anchor=tk.CENTER)
        self.tabela.column("prazo", width=90, anchor=tk.CENTER)
        self.tabela.tag_configure("atrasado", foreground="red")
        self.tabela.pack(fill=tk.BOTH, expand=True, pady=(10, 5))

        base = ttk.Frame(self)
        base.pack(fill=tk.X)
        ttk.Button(base, text="Registrar devolução",
                   command=self.devolver).pack(side=tk.LEFT)
        ttk.Button(base, text="Renovar prazo",
                   command=self.renovar).pack(side=tk.LEFT, padx=5)
        self.aviso = ttk.Label(base, text="")
        self.aviso.pack(side=tk.RIGHT)

        self.atualizar()

    def atualizar(self):
        self.livros = {f"{l['titulo']} (#{l['id']})": l["id"]
                       for l in self.bd.livros_disponiveis()}
        self.leitores = {f"{r['nome']} — {r['telefone']}": r["id"]
                         for r in self.bd.listar_leitores()}
        self.combo_livro["values"] = list(self.livros)
        self.combo_leitor["values"] = list(self.leitores)
        self.livro.set("")
        self.leitor.set("")

        self.tabela.delete(*self.tabela.get_children())
        hoje = date.today().isoformat()
        atrasados = 0
        for e in self.bd.emprestimos_abertos():
            tags = ()
            if e["prazo"] < hoje:
                tags = ("atrasado",)
                atrasados += 1
            self.tabela.insert("", tk.END, iid=e["id"], tags=tags, values=(
                e["titulo"], e["nome"], data_br(e["data_saida"]), data_br(e["prazo"])))
        self.aviso.config(text=f"{atrasados} empréstimo(s) em atraso" if atrasados
                          else "Nenhum empréstimo em atraso")

    def emprestar(self):
        if not self.livro.get() or not self.leitor.get():
            messagebox.showwarning("Empréstimo", "Escolha o livro e o leitor.")
            return
        try:
            self.bd.emprestar(self.livros[self.livro.get()],
                              self.leitores[self.leitor.get()])
        except ValueError as erro:
            messagebox.showerror("Empréstimo", str(erro))
        self.atualizar()

    def devolver(self):
        selecao = self.tabela.selection()
        if not selecao:
            messagebox.showwarning("Devolução", "Selecione um empréstimo na lista.")
            return
        self.bd.devolver(int(selecao[0]))
        self.atualizar()

    def renovar(self):
        selecao = self.tabela.selection()
        if not selecao:
            messagebox.showwarning("Renovação", "Selecione um empréstimo na lista.")
            return
        try:
            novo_prazo = self.bd.renovar(int(selecao[0]))
        except ValueError as erro:
            messagebox.showerror("Renovação", str(erro))
            return
        messagebox.showinfo("Renovação",
                            f"Novo prazo: {novo_prazo.strftime('%d/%m/%Y')}")
        self.atualizar()


class SistemaBiblioteca(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Biblioteca Comunitária")
        self.geometry("720x520")
        self.bd = BancoBiblioteca()

        self.abas = ttk.Notebook(self)
        self.abas.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)

        self.aba_livros = AbaCadastro(
            self.abas, [("titulo", "Título"), ("autor", "Autor"), ("ano", "Ano")],
            validar_livro, self.bd.incluir_livro, self.bd.listar_livros,
            self.bd.buscar_livro, self.bd.alterar_livro, self.bd.excluir_livro)
        self.aba_leitores = AbaCadastro(
            self.abas, [("nome", "Nome"), ("telefone", "Telefone")],
            validar_leitor, self.bd.incluir_leitor, self.bd.listar_leitores,
            self.bd.buscar_leitor, self.bd.alterar_leitor, self.bd.excluir_leitor)
        self.aba_emprestimos = AbaEmprestimos(self.abas, self.bd)

        self.abas.add(self.aba_livros, text="Livros")
        self.abas.add(self.aba_leitores, text="Leitores")
        self.abas.add(self.aba_emprestimos, text="Empréstimos")

        # Ao trocar de aba, a aba de empréstimos recarrega as listas
        self.abas.bind("<<NotebookTabChanged>>",
                       lambda evento: self.aba_emprestimos.atualizar())
        self.protocol("WM_DELETE_WINDOW", self.fechar)

    def fechar(self):
        self.bd.fechar()
        self.destroy()


if __name__ == "__main__":
    SistemaBiblioteca().mainloop()
