import csv
import sqlite3
import tkinter as tk
from tkinter import ttk, messagebox

from banco_produtos import BancoProdutos  # versão com o parâmetro ordem


class CadastroProdutos(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Cadastro de produtos")
        self.geometry("620x460")
        self.minsize(560, 400)

        self.bd = BancoProdutos()
        self.id_atual = None       # None: incluindo; um número: alterando
        self.ordem = "nome"        # campo usado para ordenar a tabela

        self.nome = tk.StringVar()
        self.preco = tk.StringVar()
        self.estoque = tk.StringVar()
        self.pesquisa = tk.StringVar()
        self.status = tk.StringVar()
        self.total_estoque = tk.StringVar()

        self._criar_formulario()
        self._criar_botoes()
        self._criar_barra_status()
        self._criar_tabela()

        self.protocol("WM_DELETE_WINDOW", self.fechar)
        self.atualizar_tabela()
        self.limpar()

    # ---------- Montagem da tela ----------

    def _criar_formulario(self):
        quadro = ttk.LabelFrame(self, text="Dados do produto", padding=10)
        quadro.pack(fill=tk.X, padx=10, pady=(10, 5))

        ttk.Label(quadro, text="Nome:").grid(row=0, column=0, sticky=tk.W)
        self.campo_nome = ttk.Entry(quadro, textvariable=self.nome)
        self.campo_nome.grid(row=0, column=1, columnspan=3, sticky=tk.EW, pady=3)

        ttk.Label(quadro, text="Preço (R$):").grid(row=1, column=0, sticky=tk.W)
        self.campo_preco = ttk.Entry(quadro, textvariable=self.preco, width=12)
        self.campo_preco.grid(row=1, column=1, sticky=tk.W, pady=3)

        ttk.Label(quadro, text="Estoque:").grid(row=1, column=2, sticky=tk.E,
                                                padx=(20, 5))
        ttk.Spinbox(quadro, textvariable=self.estoque, from_=0, to=99999,
                    width=8).grid(row=1, column=3, sticky=tk.W)

        quadro.columnconfigure(1, weight=1)

    def _criar_botoes(self):
        barra = ttk.Frame(self, padding=(10, 0))
        barra.pack(fill=tk.X)

        ttk.Button(barra, text="Novo", command=self.limpar).pack(side=tk.LEFT)
        ttk.Button(barra, text="Salvar", command=self.salvar).pack(side=tk.LEFT, padx=5)
        self.botao_excluir = ttk.Button(barra, text="Excluir", command=self.excluir)
        self.botao_excluir.pack(side=tk.LEFT)
        ttk.Button(barra, text="Exportar CSV", command=self.exportar_csv).pack(
            side=tk.LEFT, padx=5)

        ttk.Label(barra, text="Pesquisar:").pack(side=tk.LEFT, padx=(30, 5))
        campo_pesquisa = ttk.Entry(barra, textvariable=self.pesquisa, width=20)
        campo_pesquisa.pack(side=tk.LEFT)
        campo_pesquisa.bind("<KeyRelease>", lambda evento: self.atualizar_tabela())

    def _criar_barra_status(self):
        rodape = ttk.Frame(self, relief=tk.SUNKEN, padding=(5, 2))
        rodape.pack(side=tk.BOTTOM, fill=tk.X)
        ttk.Label(rodape, textvariable=self.status).pack(side=tk.LEFT)
        ttk.Label(rodape, textvariable=self.total_estoque).pack(side=tk.RIGHT)

    def _criar_tabela(self):
        quadro = ttk.Frame(self, padding=10)
        quadro.pack(fill=tk.BOTH, expand=True)

        colunas = ("id", "nome", "preco", "estoque")
        self.tabela = ttk.Treeview(quadro, columns=colunas, show="headings",
                                   selectmode="browse")
        for coluna, titulo, largura, alinhamento in [
            ("id", "Código", 70, tk.CENTER),
            ("nome", "Produto", 260, tk.W),
            ("preco", "Preço (R$)", 110, tk.E),
            ("estoque", "Estoque", 90, tk.E),
        ]:
            self.tabela.heading(coluna, text=titulo,
                                command=lambda c=coluna: self.ordenar(c))
            self.tabela.column(coluna, width=largura, anchor=alinhamento)

        barra = ttk.Scrollbar(quadro, orient=tk.VERTICAL, command=self.tabela.yview)
        self.tabela.configure(yscrollcommand=barra.set)
        self.tabela.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        barra.pack(side=tk.RIGHT, fill=tk.Y)

        self.tabela.bind("<<TreeviewSelect>>", self.carregar_selecionado)
        self.tabela.bind("<Double-1>", lambda evento: self.campo_preco.focus())
        self.tabela.bind("<Delete>", lambda evento: self.excluir())

    # ---------- Inclusão e listagem ----------

    def ler_formulario(self):
        nome = self.nome.get().strip()
        if not nome:
            raise ValueError("Informe o nome do produto.")
        try:
            preco = float(self.preco.get().replace(",", "."))
            estoque = int(self.estoque.get())
        except ValueError:
            raise ValueError("Preço e estoque devem ser números.")
        if preco < 0 or estoque < 0:
            raise ValueError("Preço e estoque não podem ser negativos.")
        return nome, preco, estoque

    def salvar(self):
        try:
            nome, preco, estoque = self.ler_formulario()
            if self.id_atual is None:
                novo_id = self.bd.incluir(nome, preco, estoque)
                mensagem = f"Produto {novo_id} incluído."
            else:
                self.bd.alterar(self.id_atual, nome, preco, estoque)
                mensagem = f"Produto {self.id_atual} alterado."
        except ValueError as erro:
            messagebox.showwarning("Dados inválidos", str(erro))
            return
        except sqlite3.IntegrityError:
            messagebox.showerror("Erro", "Já existe um produto com esse nome.")
            return
        self.atualizar_tabela()
        self.limpar()
        self.status.set(mensagem)

    def atualizar_tabela(self):
        self.tabela.delete(*self.tabela.get_children())
        produtos = self.bd.listar(self.pesquisa.get().strip(), self.ordem)
        total = 0
        for p in produtos:
            self.tabela.insert("", tk.END, iid=p["id"], values=(
                p["id"], p["nome"], f"{p['preco']:.2f}", p["estoque"]))
            total += p["preco"] * p["estoque"]
        self.status.set(f"{len(produtos)} produto(s) encontrado(s).")
        self.total_estoque.set(f"Valor em estoque: R$ {total:.2f}")

    def ordenar(self, coluna):
        self.ordem = coluna
        self.atualizar_tabela()

    def exportar_csv(self):
        linhas = [self.tabela.item(i, "values") for i in self.tabela.get_children()]
        try:
            with open("produtos_exportados.csv", "w", encoding="utf-8-sig",
                      newline="") as f:
                escritor = csv.writer(f, delimiter=";")
                escritor.writerow(["codigo", "nome", "preco", "estoque"])
                escritor.writerows(linhas)
        except OSError as erro:
            messagebox.showerror("Erro ao exportar", str(erro))
            return
        messagebox.showinfo("Exportação concluída",
                            f"{len(linhas)} produto(s) exportado(s) para "
                            "produtos_exportados.csv.")

    # ---------- Localização, alteração e exclusão ----------

    def carregar_selecionado(self, evento=None):
        selecao = self.tabela.selection()
        if not selecao:
            return
        produto = self.bd.buscar(int(selecao[0]))
        if produto is None:
            return
        self.id_atual = produto["id"]
        self.nome.set(produto["nome"])
        self.preco.set(f"{produto['preco']:.2f}")
        self.estoque.set(produto["estoque"])
        self.botao_excluir.state(["!disabled"])
        self.status.set(f"Editando o produto {self.id_atual}.")

    def excluir(self):
        if self.id_atual is None:
            return
        pergunta = f"Excluir o produto “{self.nome.get()}”?"
        if not messagebox.askyesno("Confirmar exclusão", pergunta):
            return
        self.bd.excluir(self.id_atual)
        self.atualizar_tabela()
        self.limpar()
        self.status.set("Produto excluído.")

    def limpar(self):
        self.id_atual = None
        self.nome.set("")
        self.preco.set("")
        self.estoque.set("0")
        if self.tabela.selection():
            self.tabela.selection_remove(*self.tabela.selection())
        self.botao_excluir.state(["disabled"])
        self.campo_nome.focus()

    def fechar(self):
        self.bd.fechar()
        self.destroy()


if __name__ == "__main__":
    CadastroProdutos().mainloop()
