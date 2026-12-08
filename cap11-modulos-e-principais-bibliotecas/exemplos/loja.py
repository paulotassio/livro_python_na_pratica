# Python na prática — 11. Módulos e principais bibliotecas
# Seção 11.3

import utilidades

preco = 1500.0
com_desconto = utilidades.aplicar_desconto(preco, 10)
total = com_desconto + utilidades.TAXA_ENTREGA

print("Preço:", utilidades.formatar_reais(preco))
print("Com desconto:", utilidades.formatar_reais(com_desconto))
print("Total com entrega:", utilidades.formatar_reais(total))
