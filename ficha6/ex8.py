palavras = ['maçã', 'banana', 'laranja', 'maçã', 'laranja', 'laranja']
contador = {}
for p in palavras:
    contador[p] = contador.get(p, 0) + 1
print(contador)
