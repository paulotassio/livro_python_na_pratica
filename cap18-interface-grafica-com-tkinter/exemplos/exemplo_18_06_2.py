# Python na prática — 18. Interface gráfica com Tkinter
# Seção 18.6
# Trecho para estudo: não é um programa completo e não funciona sozinho.

pagamento = tk.StringVar(value="pix")
for texto, valor in [("Pix", "pix"), ("Cartão", "cartao"), ("Boleto", "boleto")]:
    ttk.Radiobutton(janela, text=texto, value=valor,
                    variable=pagamento).pack(anchor=tk.W)
# pagamento.get() devolve "pix", "cartao" ou "boleto"
