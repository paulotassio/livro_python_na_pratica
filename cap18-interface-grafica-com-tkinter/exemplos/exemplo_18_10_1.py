# Python na prática — 18. Interface gráfica com Tkinter
# Seção 18.10

import tkinter as tk
from tkinter import ttk, messagebox


class CalculadoraIMC(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Calculadora de IMC")
        self.resizable(False, False)

        self.peso = tk.StringVar()
        self.altura = tk.StringVar()
        self.resultado = tk.StringVar(value="Informe o peso e a altura.")

        self._criar_widgets()

    def _criar_widgets(self):
        quadro = ttk.Frame(self, padding=15)
        quadro.pack()

        ttk.Label(quadro, text="Peso (kg):").grid(row=0, column=0, sticky=tk.W)
        campo_peso = ttk.Entry(quadro, textvariable=self.peso, width=10)
        campo_peso.grid(row=0, column=1, pady=3)

        ttk.Label(quadro, text="Altura (m):").grid(row=1, column=0, sticky=tk.W)
        ttk.Entry(quadro, textvariable=self.altura, width=10).grid(row=1, column=1, pady=3)

        ttk.Button(quadro, text="Calcular", command=self.calcular).grid(
            row=2, column=0, columnspan=2, pady=10)
        ttk.Label(quadro, textvariable=self.resultado).grid(row=3, column=0, columnspan=2)

        self.bind("<Return>", lambda evento: self.calcular())
        campo_peso.focus()

    def calcular(self):
        try:
            peso = float(self.peso.get().replace(",", "."))
            altura = float(self.altura.get().replace(",", "."))
            if peso <= 0 or altura <= 0:
                raise ValueError
        except ValueError:
            messagebox.showerror("Erro", "Digite valores numéricos maiores que zero.")
            return

        imc = peso / altura ** 2
        if imc < 18.5:
            faixa = "abaixo do peso"
        elif imc < 25:
            faixa = "peso normal"
        elif imc < 30:
            faixa = "sobrepeso"
        else:
            faixa = "obesidade"
        self.resultado.set(f"IMC {imc:.1f} — {faixa}")


if __name__ == "__main__":
    app = CalculadoraIMC()
    app.mainloop()
