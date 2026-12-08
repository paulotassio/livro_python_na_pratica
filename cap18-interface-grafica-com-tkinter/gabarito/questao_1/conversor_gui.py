# Python na prática — 18. Interface gráfica com Tkinter
# Gabarito, Questão 1

import tkinter as tk
from tkinter import ttk, messagebox


class Conversor(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Conversor de temperatura")
        self.resizable(False, False)

        quadro = ttk.Frame(self, padding=15)
        quadro.pack()

        ttk.Label(quadro, text="Celsius:").grid(row=0, column=0, sticky=tk.W)
        self.celsius = ttk.Entry(quadro, width=12)
        self.celsius.grid(row=0, column=1, padx=5)
        self.celsius.focus()

        ttk.Button(quadro, text="Converter", command=self.converter).grid(
            row=1, column=0, columnspan=2, pady=10)

        self.resultado = ttk.Label(quadro, text="")
        self.resultado.grid(row=2, column=0, columnspan=2)

        self.bind("<Return>", lambda evento: self.converter())

    def converter(self):
        try:
            c = float(self.celsius.get().replace(",", "."))
        except ValueError:
            messagebox.showerror("Erro", "Digite um número válido.")
            return
        f = c * 9 / 5 + 32
        self.resultado.config(text=f"{c:.1f} °C = {f:.1f} °F")


if __name__ == "__main__":
    Conversor().mainloop()
