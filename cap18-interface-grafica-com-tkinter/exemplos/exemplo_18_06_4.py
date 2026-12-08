# Python na prática — 18. Interface gráfica com Tkinter
# Seção 18.6
# Trecho para estudo: não é um programa completo e não funciona sozinho.

quantidade = tk.IntVar(value=1)
ttk.Spinbox(janela, from_=1, to=99, textvariable=quantidade, width=5).pack()
