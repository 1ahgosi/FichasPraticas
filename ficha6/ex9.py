vendas = {}
def registar_venda():
    produto = input("Produto: ")
    quant = int(input("Quantidade: "))
    preco = float(input("Preço unitário: "))
    if produto in vendas:
        vendas[produto][0] += quant
    else:
        vendas[produto] = [quant, preco]

def total_produto():
    produto = input("Produto: ")
    print("Total:", vendas[produto][0] * vendas[produto][1])

def total_todos():
    print("Total geral:", sum(q*p for [q,p] in vendas.values()))
