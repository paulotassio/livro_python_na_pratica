# Python na prática — 18. Interface gráfica com Tkinter
# Gabarito, Questão 3

import tkinter as tk
from tkinter import ttk, messagebox


class Inscricao(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Inscrição em curso")

        self.nome = tk.StringVar()
        self.curso = tk.StringVar()
        self.turno = tk.StringVar(value="Manhã")
        self.certificado = tk.BooleanVar()

        q = ttk.Frame(self, padding=15)
        q.pack()

        ttk.Label(q, text="Nome:").grid(row=0, column=0, sticky=tk.W)
        ttk.Entry(q, textvariable=self.nome, width=30).grid(row=0, column=1, pady=3)

        ttk.Label(q, text="Curso:").grid(row=1, column=0, sticky=tk.W)
        combo = ttk.Combobox(q, textvariable=self.curso, state="readonly", width=27,
                             values=["Python", "Banco de dados", "Interface gráfica"])
        combo.current(0)
        combo.grid(row=1, column=1, pady=3)

        ttk.Label(q, text="Turno:").grid(row=2, column=0, sticky=tk.W)
        turnos = ttk.Frame(q)
        turnos.grid(row=2, column=1, sticky=tk.W)
        for t in ("Manhã", "Tarde", "Noite"):
            ttk.Radiobutton(turnos, text=t, value=t,
                            variable=self.turno).pack(side=tk.LEFT)

        ttk.Checkbutton(q, text="Desejo receber o certificado impresso",
                        variable=self.certificado).grid(
            row=3, column=0, columnspan=2, sticky=tk.W, pady=5)

        ttk.Button(q, text="Inscrever", command=self.inscrever).grid(
            row=4, column=0, columnspan=2, pady=5)

    def inscrever(self):
        nome = self.nome.get().strip()
        if not nome:
            messagebox.showwarning("Atenção", "Informe o nome.")
            return
        impresso = "sim" if self.certificado.get() else "não"
        messagebox.showinfo(
            "Inscrição realizada",
            f"Nome: {nome}\nCurso: {self.curso.get()}\n"
            f"Turno: {self.turno.get()}\nCertificado impresso: {impresso}",
        )


if __name__ == "__main__":
    Inscricao().mainloop()
