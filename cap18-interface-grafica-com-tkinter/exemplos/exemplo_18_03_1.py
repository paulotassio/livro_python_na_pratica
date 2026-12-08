# Python na prática — 18. Interface gráfica com Tkinter
# Seção 18.3

import tkinter as tk
from tkinter import ttk


def saudar():
    nome = campo_nome.get()
    rotulo_resposta.config(text=f"Olá, {nome}! Seja bem-vindo.")


janela = tk.Tk()
janela.title("Saudação")
janela.geometry("320x160")

ttk.Label(janela, text="Digite seu nome:").pack(pady=5)

campo_nome = ttk.Entry(janela, width=30)
campo_nome.pack()

ttk.Button(janela, text="Saudar", command=saudar).pack(pady=10)

rotulo_resposta = ttk.Label(janela, text="")
rotulo_resposta.pack()

janela.mainloop()
