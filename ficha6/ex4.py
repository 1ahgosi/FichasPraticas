formandos = {'João': [8, 7, 9], 'Maria': [16, 19, 18], 'Ana': [19, 18, 20]}
nome = input("Nome do formando: ")
if nome in formandos:
    print(f"Média: {sum(formandos[nome])/len(formandos[nome])}")
else:
    print("Formando não encontrado.")
