equipas = {}
def adicionar_equipa():
    nome = input("Nome da equipa: ")
    equipas[nome] = []

def adicionar_membro():
    equipa = input("Equipe: ")
    nome = input("Nome: ")
    cargo = input("Cargo: ")
    experiencia = int(input("Experiência: "))
    equipas[equipa].append({'nome': nome, 'cargo': cargo, 'experiencia': experiencia})

def exibir_membros(equipa):
    for membro in equipas.get(equipa, []):
        print(membro)

def listar_equipas():
    for nome in equipas:
        print(nome)

def experiencia_media(equipa):
    membros = equipas.get(equipa, [])
    if membros:
        print(sum(m['experiencia'] for m in membros)/len(membros))

def equipa_maior_media():
    medias = {e: sum(m['experiencia'] for m in ms)/len(ms) for e, ms in equipas.items() if ms}
    melhor = max(medias, key=medias.get)
    print("Equipa com maior média:", melhor)
