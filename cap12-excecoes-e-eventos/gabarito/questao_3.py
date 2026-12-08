# Python na prática — 12. Exceções e eventos
# Gabarito, Questão 3

def calcular_imc(peso, altura):
    if peso <= 0:
        raise ValueError("O peso deve ser maior que zero.")
    if altura <= 0:
        raise ValueError("A altura deve ser maior que zero.")
    return peso / altura ** 2


for peso, altura in [(70, 1.75), (-5, 1.60), (80, 0)]:
    try:
        imc = calcular_imc(peso, altura)
        print(f"Peso {peso}, altura {altura}: IMC {imc:.1f}")
    except ValueError as e:
        print(f"Peso {peso}, altura {altura}: erro — {e}")
