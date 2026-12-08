# Python na prática — 6. Estruturas de repetição
# Gabarito, Questão 4
# Valores digitados no exemplo do livro: '50', '30', '42'

SECRETO = 42
acertou = False

for tentativa in range(1, 6):
    palpite = int(input(f"Tentativa {tentativa}/5 — seu palpite: "))
    if palpite == SECRETO:
        acertou = True
        break
    elif palpite < SECRETO:
        print("O número secreto é MAIOR.")
    else:
        print("O número secreto é MENOR.")

if acertou:
    print(f"Parabéns! Você acertou em {tentativa} tentativa(s).")
else:
    print(f"Suas tentativas acabaram. O número era {SECRETO}.")
