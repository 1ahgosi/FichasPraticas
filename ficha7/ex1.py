ranking = {}
def adicionar_jogador():
    nome = input("Nome: ")
    pontos = int(input("Pontuação inicial: "))
    ranking[nome] = pontos

def atualizar_pontuacao():
    nome = input("Nome: ")
    pontos = int(input("Nova pontuação: "))
    if nome in ranking:
        ranking[nome] = pontos

def mostrar_melhor():
    if ranking:
        melhor = max(ranking, key=ranking.get)
        print("Jogador com maior pontuação:", melhor, ranking[melhor])
