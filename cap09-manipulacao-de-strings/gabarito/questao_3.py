# Python na prática — 9. Manipulação de strings
# Gabarito, Questão 3
# Valores digitados no exemplo do livro: '123.456.789-09'

cpf = input("CPF: ").strip()
digitos = cpf.replace(".", "").replace("-", "")

if len(digitos) == 11 and digitos.isdigit():
    print(f"CPF (só dígitos): {digitos}")
else:
    print("CPF inválido: deve ter 11 dígitos.")
