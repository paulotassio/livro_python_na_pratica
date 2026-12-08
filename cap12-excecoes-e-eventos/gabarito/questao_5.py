# Python na prática — 12. Exceções e eventos
# Gabarito, Questão 5

estado = {"contador": 0}


def somar():
    estado["contador"] += 1
    print(f"Contador: {estado['contador']}")


def subtrair():
    estado["contador"] -= 1
    print(f"Contador: {estado['contador']}")


def zerar():
    estado["contador"] = 0
    print("Contador zerado.")


tratadores = {
    "botao_mais": somar,
    "botao_menos": subtrair,
    "botao_zerar": zerar,
}

eventos = ["botao_mais", "botao_mais", "botao_menos",
           "botao_mais", "botao_zerar", "botao_mais"]

for evento in eventos:
    tratadores[evento]()
