# Python na prática — 18. Interface gráfica com Tkinter
# Seção 18.4

import tkinter as tk
from tkinter import ttk

janela = tk.Tk()
janela.title("Frames")

dados = ttk.LabelFrame(janela, text="Dados do cliente", padding=10)
dados.pack(fill=tk.X, padx=10, pady=10)

ttk.Label(dados, text="Nome:").grid(row=0, column=0, sticky=tk.W)
ttk.Entry(dados, width=30).grid(row=0, column=1, padx=5, pady=3)
ttk.Label(dados, text="Telefone:").grid(row=1, column=0, sticky=tk.W)
ttk.Entry(dados, width=30).grid(row=1, column=1, padx=5, pady=3)

botoes = ttk.Frame(janela, padding=(10, 0, 10, 10))
botoes.pack(fill=tk.X)
ttk.Button(botoes, text="Salvar").pack(side=tk.LEFT)
ttk.Button(botoes, text="Limpar").pack(side=tk.LEFT, padx=5)
ttk.Button(botoes, text="Fechar", command=janela.destroy).pack(side=tk.RIGHT)

janela.mainloop()
