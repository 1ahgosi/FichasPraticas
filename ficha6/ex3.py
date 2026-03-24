tradutor = {'dog': 'cachorro', 'cat': 'gato', 'house': 'casa', 'car': 'carro'}
palavra = input("Insira uma palavra em inglês: ")
print(tradutor.get(palavra, "Não encontrada!"))
