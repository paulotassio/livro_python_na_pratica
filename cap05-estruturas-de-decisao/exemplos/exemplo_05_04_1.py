# Python na prática — 5. Estruturas de decisão
# Seção 5.4
# Valores digitados no exemplo do livro: '6.8', '80'

media = float(input("Média: "))
frequencia = float(input("Frequência (%): "))

if media >= 7 and frequencia >= 75:
    print("Aprovado")
elif media >= 5 and frequencia >= 75:
    print("Recuperação")
else:
    print("Reprovado")
