# Python na prática — 18. Interface gráfica com Tkinter
# Seção 18.7
# Trecho para estudo: não é um programa completo e não funciona sozinho.

from tkinter import messagebox

messagebox.showinfo("Cadastro", "Cliente salvo com sucesso!")

if messagebox.askyesno("Excluir", "Deseja realmente excluir este cliente?"):
    excluir_cliente()
