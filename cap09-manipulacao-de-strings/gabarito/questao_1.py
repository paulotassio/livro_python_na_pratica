# Python na prática — 9. Manipulação de strings
# Gabarito, Questão 1
# Valores digitados no exemplo do livro: 'Joana Maria de Albuquerque'

nome = input("Nome completo: ").strip()
partes = nome.split()

print(f"Maiúsculas: {nome.upper()}")
print(f"Minúsculas: {nome.lower()}")
print(f"Total de letras: {len(nome.replace(' ', ''))}")
print(f"Primeiro nome: {partes[0]}")
print(f"Último sobrenome: {partes[-1]}")
