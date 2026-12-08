# Python na prática — 18. Interface gráfica com Tkinter
# Seção 18.6
# Trecho para estudo: não é um programa completo e não funciona sozinho.

observacoes = tk.Text(janela, width=40, height=5)
observacoes.pack()
conteudo = observacoes.get("1.0", tk.END).strip()   # lê tudo
observacoes.delete("1.0", tk.END)                   # apaga tudo
