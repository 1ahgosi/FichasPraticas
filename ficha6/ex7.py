livros = []
def adicionar_livro():
    isbn = input("ISBN: ")
    titulo = input("Título: ")
    autor = input("Autor: ")
    ano = input("Ano: ")
    livros.append({'ISBN': isbn, 'titulo': titulo, 'autor': autor, 'ano': ano, 'disponibilidade': True})

def alterar_disponibilidade(isbn, disponivel):
    for livro in livros:
        if livro['ISBN'] == isbn:
            livro['disponibilidade'] = disponivel

def listar_disponiveis():
    for livro in livros:
        if livro['disponibilidade']:
            print(livro)

def remover_livro(isbn):
    livros[:] = [l for l in livros if l['ISBN'] != isbn]
