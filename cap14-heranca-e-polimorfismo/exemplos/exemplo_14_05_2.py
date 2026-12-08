# Python na prática — 14. Herança e polimorfismo
# Seção 14.5

class Email:
    def enviar(self, mensagem):
        print(f"[E-mail] {mensagem}")


class SMS:
    def enviar(self, mensagem):
        print(f"[SMS] {mensagem[:20]}...")


for canal in [Email(), SMS()]:
    canal.enviar("Seu pedido número 1234 foi despachado hoje.")
