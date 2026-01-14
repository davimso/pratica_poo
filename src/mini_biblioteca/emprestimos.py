from mini_biblioteca import livros
from mini_biblioteca import usuarios

class Emprestimos:
    def __init__(self,livro=livros, usuario=usuarios):

        self.ativo=True
        self.livro=livros
        self.usuario=usuarios
        self.livro.disponivel=False

    def devolver(self):
        self.ativo=False
        self.livro.disponivel=True