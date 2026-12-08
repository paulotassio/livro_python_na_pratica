# Python na prática — 12. Exceções e eventos
# Seção 12.7

def ao_clicar_calcular(texto_digitado):
    try:
        valor = float(texto_digitado)
    except ValueError:
        print("Mensagem na tela: digite um número válido.")
        return
    print(f"Mensagem na tela: o dobro é {valor * 2}")


ao_clicar_calcular("12.5")
ao_clicar_calcular("doze")
