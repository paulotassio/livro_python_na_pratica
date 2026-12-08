# Python na prática — 12. Exceções e eventos
# Seção 12.7

def ao_clicar_salvar():
    print("Salvando o cadastro...")

def ao_clicar_sair():
    print("Fechando o sistema.")

# Associa cada evento à função que o trata
tratadores = {
    "clique_salvar": ao_clicar_salvar,
    "clique_sair": ao_clicar_sair,
}

# Eventos que "aconteceram", na ordem em que o usuário agiu
eventos = ["clique_salvar", "tecla_f1", "clique_sair"]

# Laço de eventos simplificado
for evento in eventos:
    funcao = tratadores.get(evento)
    if funcao:
        funcao()
    else:
        print(f"(evento '{evento}' ignorado)")
