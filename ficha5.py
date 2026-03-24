# ===============================================
# Ficha Prática 05 – Listas
# Autor: Afonso Santos
# ===============================================

# -------- PARTE I --------

# 1. Adicionar 10 números inteiros e imprimir pela ordem de inserção
def ex1():
    numeros = [int(input(f"Introduza o {i+1}º número: ")) for i in range(10)]
    print("Números inseridos:", numeros)


# 2. Adicionar comissões mensais e calcular total anual
def ex2():
    comissoes = [float(input(f"Comissão do mês {i+1}: ")) for i in range(12)]
    print("Total anual:", sum(comissoes))


# 3. Ler 10 números e encontrar o maior (sem sort)
def ex3():
    lista = [int(input(f"Número {i+1}: ")) for i in range(10)]
    maior = lista[0]
    for num in lista:
        if num > maior:
            maior = num
    print("Maior número:", maior)


# 4. Ler 10 números e encontrar o menor (sem sort)
def ex4():
    lista = [int(input(f"Número {i+1}: ")) for i in range(10)]
    menor = lista[0]
    for num in lista:
        if num < menor:
            menor = num
    print("Menor número:", menor)


# 5. Ler até número negativo e calcular média
def ex5():
    lista = []
    while True:
        n = float(input("Introduza um número (negativo para parar): "))
        if n < 0:
            break
        lista.append(n)
    if lista:
        print("Média:", sum(lista)/len(lista))
    else:
        print("Nenhum número válido inserido.")


# 6. Verificar se lista está em ordem crescente
def ex6():
    lista = [int(input(f"Número {i+1}: ")) for i in range(10)]
    crescente = all(lista[i] <= lista[i+1] for i in range(len(lista)-1))
    print("Está em ordem crescente?" , "Sim" if crescente else "Não")


# 7. Maior valor par inserido
def ex7():
    lista = [int(input(f"Número {i+1}: ")) for i in range(10)]
    pares = [n for n in lista if n % 2 == 0]
    if pares:
        print("Maior par:", max(pares))
    else:
        print("Nenhum valor par encontrado.")


# -------- PARTE II --------

# 8. Adicionar 10 números e imprimir pela ordem inversa
def ex8():
    lista = [int(input(f"Número {i+1}: ")) for i in range(10)]
    print("Ordem inversa:", lista[::-1])


# 9. Pesquisar valor numa lista de tamanho 10
def ex9():
    lista = [int(input(f"Número {i+1}: ")) for i in range(10)]
    valor = int(input("Valor a pesquisar: "))
    print("Valor encontrado!" if valor in lista else "Valor não encontrado.")


# 10. Pesquisar valor e indicar índices de ocorrência
def ex10():
    lista = [int(input(f"Número {i+1}: ")) for i in range(10)]
    valor = int(input("Valor a pesquisar: "))
    indices = [i for i, v in enumerate(lista) if v == valor]
    if indices:
        print(f"Valor encontrado nas posições: {indices}")
    else:
        print("Valor não encontrado.")


# -------- PARTE III --------

# 11. Criar lista com tamanho definido pelo utilizador
def ex11():
    tamanho = int(input("Tamanho da lista: "))
    lista = [int(input(f"Número {i+1}: ")) for i in range(tamanho)]
    print("Lista:", lista)


# 12. Remover todas as ocorrências de um valor
def ex12():
    tamanho = int(input("Tamanho da lista: "))
    lista = [int(input(f"Número {i+1}: ")) for i in range(tamanho)]
    valor = int(input("Valor a remover: "))
    lista = [n for n in lista if n != valor]
    print("Lista atualizada:", lista)


# 13. Inserir novo valor em posição específica
def ex13():
    tamanho = int(input("Tamanho da lista: "))
    lista = [int(input(f"Número {i+1}: ")) for i in range(tamanho)]
    novo = int(input("Novo valor: "))
    pos = int(input("Posição (0 a n): "))
    if 0 <= pos <= len(lista):
        lista.insert(pos, novo)
        print("Lista atualizada:", lista)
    else:
        print("Posição inválida.")


# 14. Ordenar lista sem usar sort
def ex14():
    lista = [int(input(f"Número {i+1}: ")) for i in range(10)]
    # Bubble sort
    for i in range(len(lista)):
        for j in range(0, len(lista)-i-1):
            if lista[j] > lista[j+1]:
                lista[j], lista[j+1] = lista[j+1], lista[j]
    print("Lista ordenada:", lista)


# 15. Separar pares e ímpares
def ex15():
    lista = [int(input(f"Número {i+1}: ")) for i in range(15)]
    pares = [n for n in lista if n % 2 == 0]
    impares = [n for n in lista if n % 2 != 0]
    print("Pares:", pares)
    print("Ímpares:", impares)


# 16. Interseção de duas listas de tamanho 8
def ex16():
    lista1 = [int(input(f"Lista1 - número {i+1}: ")) for i in range(8)]
    lista2 = [int(input(f"Lista2 - número {i+1}: ")) for i in range(8)]
    intersecao = [n for n in lista1 if n in lista2]
    print("Valores presentes em ambas as listas:", intersecao)


# ===============================================
# Menu simples para testar
# ===============================================
def main():
    while True:
        print("\n=== FICHA PRÁTICA 05 - LISTAS ===")
        print("Escolha o exercício (1-16) ou 0 para sair:")
        escolha = int(input("> "))
        if escolha == 0:
            break
        elif 1 <= escolha <= 16:
            globals()[f"ex{escolha}"]()
        else:
            print("Opção inválida.")

if __name__ == "__main__":
    main()
