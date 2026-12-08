# Python na prática — 5. Estruturas de decisão
# Seção 5.1
# Valores digitados no exemplo do livro: '120'

velocidade = float(input("Velocidade do carro (km/h): "))

if velocidade > 80:
    multa = (velocidade - 80) * 5
    print("Você foi multado!")
    print(f"Valor da multa: R$ {multa:.2f}")

print("Dirija com segurança.")
