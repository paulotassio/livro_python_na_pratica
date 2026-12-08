# Python na prática — 14. Herança e polimorfismo
# Gabarito, Questão 5

from abc import ABC, abstractmethod


class Notificacao(ABC):
    def __init__(self, destinatario):
        self.destinatario = destinatario

    @abstractmethod
    def enviar(self, mensagem):
        ...


class NotificacaoEmail(Notificacao):
    def enviar(self, mensagem):
        print(f"E-mail para {self.destinatario}: {mensagem}")


class NotificacaoSMS(Notificacao):
    def enviar(self, mensagem):
        print(f"SMS para {self.destinatario}: {mensagem[:30]}")


class NotificacaoWhatsApp(Notificacao):
    def enviar(self, mensagem):
        print(f"WhatsApp para {self.destinatario}: {mensagem}")


def notificar_todos(canais, mensagem):
    for canal in canais:
        canal.enviar(mensagem)


canais = [
    NotificacaoEmail("ana@email.com"),
    NotificacaoSMS("(85) 99999-0000"),
    NotificacaoWhatsApp("(85) 98888-1111"),
]
notificar_todos(canais, "Sua matrícula no curso de Python foi confirmada!")
