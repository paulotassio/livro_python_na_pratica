# Python na prática — 18. Interface gráfica com Tkinter
# Seção 18.4

import tkinter as tk
from tkinter import ttk

janela = tk.Tk()
janela.title("pack")

ttk.Label(janela, text="Topo").pack(side=tk.TOP, fill=tk.X)
ttk.Button(janela, text="Esquerda").pack(side=tk.LEFT, padx=5, pady=5)
ttk.Button(janela, text="Direita").pack(side=tk.RIGHT, padx=5, pady=5)

janela.mainloop()
