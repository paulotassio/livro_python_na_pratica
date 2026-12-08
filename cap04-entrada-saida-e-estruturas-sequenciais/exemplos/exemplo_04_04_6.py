# Python na prática — 4. Entrada, saída e estruturas sequenciais
# Seção 4.4

salario = 12345.678
texto = f"{salario:,.2f}"
texto = texto.replace(",", "X").replace(".", ",").replace("X", ".")
print(f"R$ {texto}")
