# Python na prática — 18. Interface gráfica com Tkinter
# Seção 18.5

import tkinter as tk
from tkinter import ttk


def atualizar():
    resultado.set(f"Você digitou {len(texto.get())} caracteres.")


janela = tk.Tk()
janela.title("Variáveis de controle")

texto = tk.StringVar()
resultado = tk.StringVar(value="Digite algo e clique em Contar.")

ttk.Entry(janela, textvariable=texto, width=35).pack(padx=10, pady=5)
ttk.Button(janela, text="Contar", command=atualizar).pack()
ttk.Label(janela, textvariable=resultado).pack(padx=10, pady=5)

janela.mainloop()
