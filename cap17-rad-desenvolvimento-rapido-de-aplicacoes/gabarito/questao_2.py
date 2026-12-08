# Python na prática — 17. RAD: desenvolvimento rápido de aplicações
# Gabarito, Questão 2

requisitos = [
    {"descricao": "Registrar empréstimo", "prioridade": "M", "horas": 6},
    {"descricao": "Registrar devolução", "prioridade": "M", "horas": 4},
    {"descricao": "Listar emprestadas", "prioridade": "M", "horas": 3},
    {"descricao": "Cadastrar ferramentas", "prioridade": "S", "horas": 8},
    {"descricao": "Histórico por pessoa", "prioridade": "S", "horas": 5},
    {"descricao": "Avisar atrasos", "prioridade": "C", "horas": 6},
    {"descricao": "Aplicativo para celular", "prioridade": "W", "horas": 80},
]

ORDEM = {"M": 0, "S": 1, "C": 2}


def planejar_ciclos(requisitos, horas_por_ciclo):
    pendentes = [r for r in requisitos if r["prioridade"] != "W"]
    pendentes.sort(key=lambda r: ORDEM[r["prioridade"]])
    ciclos = []
    atual, horas = [], 0
    for r in pendentes:
        if horas + r["horas"] > horas_por_ciclo:
            ciclos.append(atual)
            atual, horas = [], 0
        atual.append(r)
        horas += r["horas"]
    if atual:
        ciclos.append(atual)
    return ciclos


for numero, ciclo in enumerate(planejar_ciclos(requisitos, 16), start=1):
    total = sum(r["horas"] for r in ciclo)
    print(f"Ciclo {numero} ({total} h):")
    for r in ciclo:
        print(f"  [{r['prioridade']}] {r['descricao']} — {r['horas']} h")
