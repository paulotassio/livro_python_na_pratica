# Python na prática — 4. Entrada, saída e estruturas sequenciais
# Seção 4.6
# Valores digitados no exemplo do livro: '12.5', '30', '45.90'

# Entrada
largura = float(input("Largura do terreno (m): "))
comprimento = float(input("Comprimento do terreno (m): "))
preco_metro = float(input("Preço do metro de cerca (R$): "))

# Processamento
area = largura * comprimento
perimetro = 2 * (largura + comprimento)
custo = perimetro * preco_metro

# Saída
print()
print(f"Área: {area:.2f} m²")
print(f"Perímetro: {perimetro:.2f} m")
print(f"Custo da cerca: R$ {custo:.2f}")
