# Python na prática — 18. Interface gráfica com Tkinter
# Seção 18.11

import tkinter as tk
from tkinter import ttk


class Aplicacao(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Sistema")
        self.geometry("400x250")

        barra = tk.Menu(self)
        menu_arquivo = tk.Menu(barra, tearoff=False)
        menu_arquivo.add_command(label="Novo", command=self.novo)
        menu_arquivo.add_separator()
        menu_arquivo.add_command(label="Sair", command=self.destroy)
        barra.add_cascade(label="Arquivo", menu=menu_arquivo)

        menu_ajuda = tk.Menu(barra, tearoff=False)
        menu_ajuda.add_command(label="Sobre", command=self.sobre)
        barra.add_cascade(label="Ajuda", menu=menu_ajuda)

        self.config(menu=barra)
        self.status = ttk.Label(self, text="Pronto.")
        self.status.pack(side=tk.BOTTOM, fill=tk.X)

    def novo(self):
        self.status.config(text="Novo documento criado.")

    def sobre(self):
        janela = tk.Toplevel(self)
        janela.title("Sobre")
        janela.resizable(False, False)
        ttk.Label(janela, text="Sistema de exemplo\nPython na prática",
                  justify=tk.CENTER, padding=20).pack()
        ttk.Button(janela, text="Fechar", command=janela.destroy).pack(pady=(0, 10))
        janela.transient(self)    # fica sempre na frente da janela principal
        janela.grab_set()         # bloqueia a janela principal enquanto estiver aberta


if __name__ == "__main__":
    Aplicacao().mainloop()
