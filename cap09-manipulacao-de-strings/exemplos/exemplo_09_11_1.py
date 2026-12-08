# Python na prática — 9. Manipulação de strings
# Seção 9.11
# Valores digitados no exemplo do livro: '  carlos eduardo souza  ', 'carlos@email', 'carlos@email.com', '(85) 98765-4321'

# Nome: remove espaços extras e padroniza as iniciais
nome = input("Nome completo: ").strip().title()

# E-mail: deve ter um @ e um ponto depois dele
email = input("E-mail: ").strip().lower()
while "@" not in email or "." not in email[email.find("@"):]:
    print("E-mail inválido.")
    email = input("E-mail: ").strip().lower()

# Telefone: mantém apenas os dígitos
telefone = input("Telefone: ")
apenas_digitos = ""
for caractere in telefone:
    if caractere.isdigit():
        apenas_digitos += caractere

primeiro_nome = nome.split()[0]
print()
print(f"Cadastro de {primeiro_nome} concluído.")
print(f"Nome: {nome}")
print(f"E-mail: {email}")
print(f"Telefone: {apenas_digitos} ({len(apenas_digitos)} dígitos)")
