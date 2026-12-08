# Python na prática — 13. Classes e objetos
# Gabarito, Questão 5

class Livro:
    def __init__(self, titulo, autor):
        self.titulo = titulo
        self.autor = autor
        self.disponivel = True


class Biblioteca:
    def __init__(self):
        self.livros = []

    def cadastrar(self, livro):
        self.livros.append(livro)

    def _buscar(self, titulo):
        for livro in self.livros:
            if livro.titulo.lower() == titulo.lower():
                return livro
        return None

    def emprestar(self, titulo):
        livro = self._buscar(titulo)
        if livro is None:
            print(f"“{titulo}” não pertence ao acervo.")
        elif not livro.disponivel:
            print(f"“{livro.titulo}” já está emprestado.")
        else:
            livro.disponivel = False
            print(f"“{livro.titulo}” emprestado com sucesso.")

    def devolver(self, titulo):
        livro = self._buscar(titulo)
        if livro is not None and not livro.disponivel:
            livro.disponivel = True
            print(f"“{livro.titulo}” devolvido.")

    def listar_disponiveis(self):
        print("Disponíveis:")
        for livro in self.livros:
            if livro.disponivel:
                print(f"  {livro.titulo} — {livro.autor}")


b = Biblioteca()
b.cadastrar(Livro("Dom Casmurro", "Machado de Assis"))
b.cadastrar(Livro("Vidas Secas", "Graciliano Ramos"))
b.cadastrar(Livro("O Quinze", "Rachel de Queiroz"))

b.emprestar("vidas secas")
b.emprestar("Vidas Secas")
b.emprestar("Iracema")
b.listar_disponiveis()
b.devolver("Vidas Secas")
