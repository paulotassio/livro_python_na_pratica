# Python na prática — 17. RAD: desenvolvimento rápido de aplicações
# Gabarito, Questão 1

requisitos = [
    {"descricao": "Registrar empréstimo de ferramenta", "prioridade": "M"},
    {"descricao": "Registrar devolução", "prioridade": "M"},
    {"descricao": "Listar ferramentas emprestadas", "prioridade": "M"},
    {"descricao": "Cadastrar ferramentas e seus donos", "prioridade": "S"},
    {"descricao": "Avisar sobre empréstimos atrasados", "prioridade": "C"},
    {"descricao": "Aplicativo para celular", "prioridade": "W"},
    {"descricao": "Histórico de empréstimos por pessoa", "prioridade": "S"},
]

NOMES = {"M": "Obrigatório", "S": "Importante", "C": "Desejável", "W": "Fica para depois"}

for codigo in "MSCW":
    print(f"{NOMES[codigo]}:")
    for r in requisitos:
        if r["prioridade"] == codigo:
            print(f"  - {r['descricao']}")
