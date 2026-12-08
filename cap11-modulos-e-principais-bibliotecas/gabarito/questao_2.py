# Python na prática — 11. Módulos e principais bibliotecas
# Gabarito, Questão 2
# Valores digitados no exemplo do livro: '15/08/1990'

from datetime import datetime, date

DIAS = ["segunda-feira", "terça-feira", "quarta-feira", "quinta-feira",
        "sexta-feira", "sábado", "domingo"]

texto = input("Data de nascimento (dd/mm/aaaa): ")
nascimento = datetime.strptime(texto, "%d/%m/%Y").date()
hoje = date(2026, 12, 7)

dias_vividos = (hoje - nascimento).days
print(f"Você já viveu {dias_vividos} dias.")
print(f"Você nasceu numa {DIAS[nascimento.weekday()]}.")
