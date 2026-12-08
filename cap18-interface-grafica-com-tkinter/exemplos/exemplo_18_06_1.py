# Python na prática — 18. Interface gráfica com Tkinter
# Seção 18.6
# Trecho para estudo: não é um programa completo e não funciona sozinho.

receber_email = tk.BooleanVar(value=True)
ttk.Checkbutton(janela, text="Receber novidades por e-mail",
                variable=receber_email).pack()
# receber_email.get() devolve True ou False
