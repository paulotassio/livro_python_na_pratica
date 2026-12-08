# Python na prática — 7. Listas e tuplas
# Gabarito, Questão 3

temperaturas = [28.5, 31.0, 26.4, 33.2, 29.8, 35.1, 27.0]

acima_de_30 = [t for t in temperaturas if t > 30]
em_fahrenheit = [round(t * 9 / 5 + 32, 1) for t in temperaturas]

print("Acima de 30 °C:", acima_de_30)
print("Em Fahrenheit:", em_fahrenheit)
