# Python na prática — 18. Interface gráfica com Tkinter
# Seção 18.4

import tkinter as tk
from tkinter import ttk

janela = tk.Tk()
janela.title("Cadastro")

ttk.Label(janela, text="Nome:").grid(row=0, column=0, sticky=tk.W, padx=5, pady=5)
ttk.Entry(janela, width=30).grid(row=0, column=1, padx=5, pady=5)

ttk.Label(janela, text="E-mail:").grid(row=1, column=0, sticky=tk.W, padx=5, pady=5)
ttk.Entry(janela, width=30).grid(row=1, column=1, padx=5, pady=5)

ttk.Label(janela, text="Cidade:").grid(row=2, column=0, sticky=tk.W, padx=5, pady=5)
ttk.Entry(janela, width=30).grid(row=2, column=1, padx=5, pady=5)

ttk.Button(janela, text="Salvar").grid(row=3, column=0, columnspan=2, pady=10)

janela.mainloop()
