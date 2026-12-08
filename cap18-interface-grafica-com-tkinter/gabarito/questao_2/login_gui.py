# Python na prática — 18. Interface gráfica com Tkinter
# Gabarito, Questão 2

import tkinter as tk
from tkinter import ttk, messagebox

USUARIO = "admin"
SENHA = "1234"


class Login(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Acesso ao sistema")
        self.resizable(False, False)

        self.usuario = tk.StringVar()
        self.senha = tk.StringVar()

        quadro = ttk.Frame(self, padding=20)
        quadro.pack()

        ttk.Label(quadro, text="Usuário:").grid(row=0, column=0, sticky=tk.W, pady=3)
        campo = ttk.Entry(quadro, textvariable=self.usuario, width=20)
        campo.grid(row=0, column=1, pady=3)
        campo.focus()

        ttk.Label(quadro, text="Senha:").grid(row=1, column=0, sticky=tk.W, pady=3)
        self.campo_senha = ttk.Entry(quadro, textvariable=self.senha, show="*", width=20)
        self.campo_senha.grid(row=1, column=1, pady=3)

        ttk.Button(quadro, text="Entrar", command=self.entrar).grid(
            row=2, column=0, columnspan=2, pady=(10, 0))
        self.bind("<Return>", lambda evento: self.entrar())

    def entrar(self):
        if self.usuario.get() == USUARIO and self.senha.get() == SENHA:
            messagebox.showinfo("Bem-vindo", f"Olá, {self.usuario.get()}!")
        else:
            messagebox.showerror("Erro", "Usuário ou senha incorretos.")
            self.senha.set("")
            self.campo_senha.focus()


if __name__ == "__main__":
    Login().mainloop()
