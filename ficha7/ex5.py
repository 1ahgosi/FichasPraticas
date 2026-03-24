filmes = {}
def adicionar_filme():
    titulo = input("Título: ")
    diretor = input("Diretor: ")
    ano = input("Ano: ")
    categoria = input("Categoria: ")
    avaliacao = float(input("Avaliação: "))
    filmes[titulo] = {'diretor': diretor, 'ano': ano, 'categoria': categoria, 'avaliacao': avaliacao}

def atualizar_avaliacao(titulo):
    if titulo in filmes:
        filmes[titulo]['avaliacao'] = float(input("Nova avaliação: "))

def listar_todos():
    for titulo, dados in sorted(filmes.items(), key=lambda x: -x[1]['avaliacao']):
        print(titulo, dados)
# Funções para consultar título, diretor, categoria, melhor/pior filme
