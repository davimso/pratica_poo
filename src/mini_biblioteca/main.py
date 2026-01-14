from mini_biblioteca.usuarios import Usuarios  
from mini_biblioteca.livros import Livros      
from mini_biblioteca.emprestimos import Emprestimos
def fluxoPrincipal():
    usuario=Usuarios( nome='Davi', id_usuario='US01' )
    livro=Livros( titulo="Senhor dos Aneis: A sociedade do anel", autor="JRR Tolkien",codigo='001')

    # inicio do fluxo
    print(f"Livro: {livro.titulo} | Disponível: {livro.disponivel}")
    print(f"Usuário: {usuario.nome}")
    print('_'*25)
    
    # emprestimo
    emprestimo = Emprestimos(livro, usuario)
    print(f"Empréstimo realizado!")
    print(f"Estado do livro agora: {'Disponível' if livro.disponivel else 'Indisponível'}")
    print(f"Status do empréstimo: {'Ativo' if emprestimo.ativo else 'Finalizado'}")
    print('_'*25)

    #devolução
    emprestimo.devolver()
    print(f"Livro devolvido!")
    print(f"Estado final do livro: {'Disponível' if livro.disponivel else 'Indisponível'}")
    print(f"Status final do empréstimo: {'Ativo' if emprestimo.ativo else 'Finalizado'}")
    print('_'*25)

if __name__ == "__main__":
    fluxoPrincipal()