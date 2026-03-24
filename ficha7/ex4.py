atletas = {}
def adicionar_atleta():
    nome = input("Nome: ")
    desporto = input("Desporto: ")
    pais = input("País: ")
    atletas[nome] = {'desporto': desporto, 'pais': pais}

def consultar_por_desporto(desporto):
    for nome, info in atletas.items():
        if info['desporto'] == desporto:
            print(nome, info['pais'])

def consultar_por_pais(pais):
    for nome, info in atletas.items():
        if info['pais'] == pais:
            print(nome, info['desporto'])

def listar_todos():
    for nome, info in atletas.items():
        print(nome, info)
