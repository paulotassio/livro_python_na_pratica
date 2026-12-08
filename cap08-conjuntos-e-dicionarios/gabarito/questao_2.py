# Python na prática — 8. Conjuntos e dicionários
# Gabarito, Questão 2

ana = {"Matrix", "Up", "Coco", "Shrek"}
beto = {"Up", "Avatar", "Shrek", "Rocky"}

print("Os dois gostam:", sorted(ana & beto))
print("Só a Ana gosta:", sorted(ana - beto))
print("Todos os filmes:", sorted(ana | beto))
