# Python na prática — 11. Módulos e principais bibliotecas
# Seção 11.4

import time

inicio = time.time()
print("Processando...")
time.sleep(2)            # pausa de 2 segundos
fim = time.time()
print(f"Tempo gasto: {fim - inicio:.1f} s")
