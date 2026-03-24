compras = {}
while True:
    produto = input("Produto (ENTER para sair): ")
    if produto == '':
        break
    preco = float(input("Preço: "))
    compras[produto] = preco
print(compras)
print("Total:", sum(compras.values()))
