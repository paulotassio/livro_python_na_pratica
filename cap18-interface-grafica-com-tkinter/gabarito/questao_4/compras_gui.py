# Python na prática — 18. Interface gráfica com Tkinter
# Gabarito, Questão 4

import tkinter as tk
from tkinter import ttk


class ListaCompras(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Lista de compras")

        topo = ttk.Frame(self, padding=10)
        topo.pack(fill=tk.X)
        self.item = ttk.Entry(topo, width=25)
        self.item.pack(side=tk.LEFT)
        self.item.bind("<Return>", lambda evento: self.adicionar())
        self.item.focus()
        ttk.Button(topo, text="Adicionar", command=self.adicionar).pack(
            side=tk.LEFT, padx=5)

        self.tabela = ttk.Treeview(self, columns=("item",), show="headings", height=8)
        self.tabela.heading("item", text="Item")
        self.tabela.pack(fill=tk.BOTH, expand=True, padx=10)

        base = ttk.Frame(self, padding=10)
        base.pack(fill=tk.X)
        ttk.Button(base, text="Remover selecionado",
                   command=self.remover).pack(side=tk.LEFT)
        self.contador = ttk.Label(base, text="0 itens")
        self.contador.pack(side=tk.RIGHT)

    def adicionar(self):
        texto = self.item.get().strip()
        if texto:
            self.tabela.insert("", tk.END, values=(texto,))
            self.item.delete(0, tk.END)
            self.atualizar_contador()

    def remover(self):
        for linha in self.tabela.selection():
            self.tabela.delete(linha)
        self.atualizar_contador()

    def atualizar_contador(self):
        total = len(self.tabela.get_children())
        self.contador.config(text=f"{total} {'item' if total == 1 else 'itens'}")


if __name__ == "__main__":
    ListaCompras().mainloop()
