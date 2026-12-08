# Python na prática — 18. Interface gráfica com Tkinter
# Gabarito, Questão 5

import tkinter as tk
from tkinter import ttk, messagebox


class Calculadora(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Calculadora")
        self.resizable(False, False)

        q = ttk.Frame(self, padding=15)
        q.pack()

        self.a = ttk.Entry(q, width=12)
        self.b = ttk.Entry(q, width=12)
        self.a.grid(row=0, column=0, columnspan=2, pady=3)
        self.b.grid(row=0, column=2, columnspan=2, pady=3, padx=(5, 0))

        for coluna, simbolo in enumerate(["+", "−", "×", "÷"]):
            ttk.Button(q, text=simbolo, width=4,
                       command=lambda s=simbolo: self.calcular(s)).grid(
                row=1, column=coluna, padx=2, pady=8)

        self.resultado = ttk.Label(q, text="Resultado:", font=("TkDefaultFont", 12))
        self.resultado.grid(row=2, column=0, columnspan=4)

    def calcular(self, operacao):
        try:
            a = float(self.a.get().replace(",", "."))
            b = float(self.b.get().replace(",", "."))
            if operacao == "+":
                r = a + b
            elif operacao == "−":
                r = a - b
            elif operacao == "×":
                r = a * b
            else:
                r = a / b
        except ValueError:
            messagebox.showerror("Erro", "Digite dois números válidos.")
            return
        except ZeroDivisionError:
            messagebox.showerror("Erro", "Não é possível dividir por zero.")
            return
        self.resultado.config(text=f"Resultado: {r:g}")


if __name__ == "__main__":
    Calculadora().mainloop()
