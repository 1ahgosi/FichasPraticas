def ValorInteiro (num):
    num = int(input("Introduza um número inteiro: "))
    if num > 0:
        return num
    else:
        print("ERRO: o número tem de ser maior que zero")

def ImprimirNumero (num):
    print("*" * num)

def numeroMaisPequeno (num1, num2, num3, menor):
    num1 = int(input("Introduza o primeiro número inteiro: "))
    num2 = int(input("Introduza o primeiro número inteiro: "))
    num3 = int(input("Introduza o primeiro número inteiro: "))
    if num1 < num2 and num1 < num3:
        print("O numero mais pequeno é:" * num1)
    elif num2 < num3 and num2 < num1:
        print("O numero mais pequeno é:" * num2)
    elif num3 < num2 and num3 < num1:
        print("O numero mais pequeno é:" * num2)