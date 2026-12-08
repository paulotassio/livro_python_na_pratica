# Python na prática — 18. Interface gráfica com Tkinter
# Seção 18.6
# Trecho para estudo: não é um programa completo e não funciona sozinho.

estado = tk.StringVar()
combo = ttk.Combobox(janela, textvariable=estado, state="readonly",
                     values=["CE", "PE", "RN", "PB", "PI"])
combo.current(0)          # seleciona a primeira opção
combo.pack()
# estado.get() devolve a sigla escolhida
