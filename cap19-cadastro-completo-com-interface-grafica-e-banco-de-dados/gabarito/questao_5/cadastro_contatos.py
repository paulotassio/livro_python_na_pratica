# Python na prática — 19. Cadastro completo com interface gráfica e banco de dados
# Gabarito, Questão 5

import sqlite3
import tkinter as tk
from tkinter import ttk, messagebox

from banco_contatos import BancoContatos

CAMPOS = [("nome", "Nome"), ("telefone", "Telefone"),
          ("email", "E-mail"), ("cidade", "Cidade")]


class CadastroContatos(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Cadastro de contatos")
        self.geometry("680x460")

        self.bd = BancoContatos()
        self.id_atual = None
        self.valores = {campo: tk.StringVar() for campo, _ in CAMPOS}
        self.pesquisa = tk.StringVar()
        self.status = tk.StringVar()

        # Formulário: um rótulo e um campo para cada item de CAMPOS
        form = ttk.LabelFrame(self, text="Dados do contato", padding=10)
        form.pack(fill=tk.X, padx=10, pady=(10, 5))
        for linha, (campo, titulo) in enumerate(CAMPOS):
            ttk.Label(form, text=f"{titulo}:").grid(row=linha, column=0, sticky=tk.W)
            ttk.Entry(form, textvariable=self.valores[campo]).grid(
                row=linha, column=1, sticky=tk.EW, pady=2)
        form.columnconfigure(1, weight=1)

        # Botões e pesquisa
        barra = ttk.Frame(self, padding=(10, 0))
        barra.pack(fill=tk.X)
        ttk.Button(barra, text="Novo", command=self.limpar).pack(side=tk.LEFT)
        ttk.Button(barra, text="Salvar", command=self.salvar).pack(side=tk.LEFT, padx=5)
        ttk.Button(barra, text="Excluir", command=self.excluir).pack(side=tk.LEFT)
        ttk.Label(barra, text="Pesquisar:").pack(side=tk.LEFT, padx=(30, 5))
        busca = ttk.Entry(barra, textvariable=self.pesquisa)
        busca.pack(side=tk.LEFT)
        busca.bind("<KeyRelease>", lambda evento: self.atualizar_tabela())

        ttk.Label(self, textvariable=self.status, relief=tk.SUNKEN,
                  padding=(5, 2)).pack(side=tk.BOTTOM, fill=tk.X)

        # Tabela
        colunas = [campo for campo, _ in CAMPOS]
        self.tabela = ttk.Treeview(self, columns=colunas, show="headings",
                                   selectmode="browse")
        for campo, titulo in CAMPOS:
            self.tabela.heading(campo, text=titulo)
            self.tabela.column(campo, width=150)
        self.tabela.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        self.tabela.bind("<<TreeviewSelect>>", self.carregar_selecionado)

        self.protocol("WM_DELETE_WINDOW", self.fechar)
        self.atualizar_tabela()

    def ler_formulario(self):
        dados = {campo: var.get().strip() for campo, var in self.valores.items()}
        if not dados["nome"]:
            raise ValueError("Informe o nome.")
        if dados["email"] and "@" not in dados["email"]:
            raise ValueError("E-mail inválido.")
        dados["email"] = dados["email"] or None   # vazio vira NULL no banco
        return dados

    def salvar(self):
        try:
            d = self.ler_formulario()
            if self.id_atual is None:
                self.bd.incluir(d["nome"], d["telefone"], d["email"], d["cidade"])
            else:
                self.bd.alterar(self.id_atual, d["nome"], d["telefone"],
                                d["email"], d["cidade"])
        except ValueError as erro:
            messagebox.showwarning("Dados inválidos", str(erro))
            return
        except sqlite3.IntegrityError:
            messagebox.showerror("Erro", "Já existe um contato com esse e-mail.")
            return
        self.limpar()
        self.atualizar_tabela()

    def atualizar_tabela(self):
        self.tabela.delete(*self.tabela.get_children())
        contatos = self.bd.listar(self.pesquisa.get().strip())
        for c in contatos:
            self.tabela.insert("", tk.END, iid=c["id"],
                               values=[c[campo] or "" for campo, _ in CAMPOS])
        self.status.set(f"{len(contatos)} contato(s).")

    def carregar_selecionado(self, evento=None):
        selecao = self.tabela.selection()
        if selecao:
            contato = self.bd.buscar(int(selecao[0]))
            self.id_atual = contato["id"]
            for campo, var in self.valores.items():
                var.set(contato[campo] or "")

    def excluir(self):
        if self.id_atual is None:
            return
        if messagebox.askyesno("Excluir", "Excluir o contato selecionado?"):
            self.bd.excluir(self.id_atual)
            self.limpar()
            self.atualizar_tabela()

    def limpar(self):
        self.id_atual = None
        for var in self.valores.values():
            var.set("")

    def fechar(self):
        self.bd.fechar()
        self.destroy()


if __name__ == "__main__":
    CadastroContatos().mainloop()
