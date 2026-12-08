# Python na prática — 11. Módulos e principais bibliotecas
# Seção 11.4

from datetime import date, datetime, timedelta

vencimento = date(2026, 12, 25)
pagamento = date(2026, 12, 7)

dias = (vencimento - pagamento).days
print(f"Faltam {dias} dias para o vencimento.")

nova_data = vencimento + timedelta(days=30)
print(nova_data)
print(nova_data.strftime("%d/%m/%Y"))

momento = datetime(2026, 12, 7, 14, 30)
print(momento.strftime("%d/%m/%Y às %H:%M"))

convertida = datetime.strptime("15/03/2027", "%d/%m/%Y")
print(convertida.year, convertida.month, convertida.day)
