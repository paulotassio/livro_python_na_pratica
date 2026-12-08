# Python na prática — 18. Interface gráfica com Tkinter
# Seção 18.8

import tkinter as tk
from tkinter import ttk


def calcular(evento=None):
    try:
        valor = float(entrada.get())
        resultado.config(text=f"O dobro é {valor * 2}")
    except ValueError:
        resultado.config(text="Digite um número válido.")


janela = tk.Tk()
janela.title("Enter calcula")

entrada = ttk.Entry(janela)
entrada.pack(padx=10, pady=5)
entrada.bind("<Return>", calcular)
entrada.focus()

ttk.Button(janela, text="Calcular", command=calcular).pack()
resultado = ttk.Label(janela, text="")
resultado.pack(pady=5)

janela.bind("<Escape>", lambda evento: janela.destroy())
janela.mainloop()
