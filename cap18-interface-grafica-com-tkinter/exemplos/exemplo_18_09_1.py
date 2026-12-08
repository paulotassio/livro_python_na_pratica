# Python na prática — 18. Interface gráfica com Tkinter
# Seção 18.9

import tkinter as tk
from tkinter import ttk


def mostrar_selecionado(evento):
    selecao = tabela.selection()
    if selecao:
        valores = tabela.item(selecao[0], "values")
        rotulo.config(text=f"Selecionado: {valores[1]} — R$ {valores[2]}")


janela = tk.Tk()
janela.title("Produtos")

colunas = ("id", "nome", "preco")
tabela = ttk.Treeview(janela, columns=colunas, show="headings", height=6)

tabela.heading("id", text="Código")
tabela.heading("nome", text="Produto")
tabela.heading("preco", text="Preço (R$)")
tabela.column("id", width=60, anchor=tk.CENTER)
tabela.column("nome", width=180)
tabela.column("preco", width=90, anchor=tk.E)

barra = ttk.Scrollbar(janela, orient=tk.VERTICAL, command=tabela.yview)
tabela.configure(yscrollcommand=barra.set)

tabela.grid(row=0, column=0, padx=(10, 0), pady=10)
barra.grid(row=0, column=1, sticky=tk.NS, pady=10, padx=(0, 10))

produtos = [(1, "Caderno", 18.90), (2, "Caneta", 2.50), (3, "Mochila", 129.90)]
for codigo, nome, preco in produtos:
    tabela.insert("", tk.END, values=(codigo, nome, f"{preco:.2f}"))

tabela.bind("<<TreeviewSelect>>", mostrar_selecionado)

rotulo = ttk.Label(janela, text="Clique num produto.")
rotulo.grid(row=1, column=0, columnspan=2, pady=(0, 10))

janela.mainloop()
