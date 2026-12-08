# Python na prática — 13. Classes e objetos
# Gabarito, Questão 2

class Aluno:
    def __init__(self, nome):
        self.nome = nome
        self.notas = []

    def adicionar_nota(self, nota):
        if not 0 <= nota <= 10:
            raise ValueError("A nota deve estar entre 0 e 10.")
        self.notas.append(nota)

    def media(self):
        if not self.notas:
            return 0.0
        return sum(self.notas) / len(self.notas)

    def situacao(self):
        return "Aprovado" if self.media() >= 7 else "Reprovado"


aluno = Aluno("Tiago")
for nota in [8.0, 6.5, 12, 9.0]:
    try:
        aluno.adicionar_nota(nota)
    except ValueError as e:
        print(f"Nota {nota} recusada: {e}")

print(f"{aluno.nome}: notas {aluno.notas}")
print(f"Média {aluno.media():.2f} — {aluno.situacao()}")
