# Python na prática — 9. Manipulação de strings
# Gabarito, Questão 5
# Valores digitados no exemplo do livro: 'python2026'

senha = input("Senha: ")

tem_maiuscula = False
tem_minuscula = False
tem_digito = False
for c in senha:
    if c.isupper():
        tem_maiuscula = True
    elif c.islower():
        tem_minuscula = True
    elif c.isdigit():
        tem_digito = True

problemas = []
if len(senha) < 8:
    problemas.append("ter pelo menos 8 caracteres")
if not tem_maiuscula:
    problemas.append("ter uma letra maiúscula")
if not tem_minuscula:
    problemas.append("ter uma letra minúscula")
if not tem_digito:
    problemas.append("ter um dígito")

if problemas:
    print("Senha fraca. Ela precisa:")
    for p in problemas:
        print(f"- {p}")
else:
    print("Senha forte!")
