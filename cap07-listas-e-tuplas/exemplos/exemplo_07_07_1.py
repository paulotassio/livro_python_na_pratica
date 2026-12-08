# Python na prática — 7. Listas e tuplas
# Seção 7.7

notas = [4.5, 8.0, 6.5, 9.0, 3.0]
aprovadas = []
for n in notas:
    if n >= 6:
        aprovadas.append(n)
print(aprovadas)
