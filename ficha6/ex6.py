contatos = []
def adicionar_contato():
    nome = input("Nome completo: ")
    telefone = input("Telefone: ")
    email = input("Email: ")
    cidade = input("Cidade: ")
    contatos.append({'nome': nome, 'telefone': telefone, 'email': email, 'cidade': cidade})

def atualizar_contato():
    nome = input("Nome do contato: ")
    for c in contatos:
        if c['nome'] == nome:
            c['telefone'] = input("Novo telefone: ")
            c['email'] = input("Novo email: ")
            c['cidade'] = input("Nova cidade: ")

def excluir_contato():
    nome = input("Nome do contato: ")
    contatos[:] = [c for c in contatos if c['nome'] != nome]

def listar_contatos():
    for c in contatos:
        print(c)

# Use as funções conforme menu que desenhares!
