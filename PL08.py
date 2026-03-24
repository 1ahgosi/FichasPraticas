
# PL08 - Programação Aplicada à Cibersegurança II
# Autor: Afonso Santos (exemplo)
# ---------------- Parte I ----------------

def ler_inteiro_positivo():
    while True:
        try:
            n = int(input("Introduza um número: "))
            if n > 0:
                return n
        except ValueError:
            pass

def imprimir_asteriscos(n):
    print("*" * n)

def numeroMaisPequeno(a, b, c):
    return min(a, b, c)

def media(a, b, c):
    return (a + b + c) / 3

def calcularAreaRetangulo(base, altura):
    return base * altura

def imprimirTabuada(n):
    for i in range(1, 11):
        print(f"{n} x {i} = {n*i}")

# ---------------- Parte II ----------------

def par(num):
    return num % 2 == 0

def positivo(num):
    return num >= 0

def primo(num):
    if num < 2:
        return False
    for i in range(2, int(num ** 0.5) + 1):
        if num % i == 0:
            return False
    return True

def perfeito(num):
    soma = 0
    for i in range(1, num):
        if num % i == 0:
            soma += i
    return soma == num

def triangular(num):
    soma = 0
    i = 1
    while soma < num:
        soma += i
        i += 1
    return soma == num

def analise_numero():
    n = int(input("Número: "))
    while True:
        print("""
1. Par ou Ímpar
2. Positivo ou Negativo
3. Primo ou Não Primo
4. Perfeito ou Não Perfeito
5. Triangular ou Não Triangular
6. Trocar de Número
0. Sair
""")
        op = input("Opção: ")
        if op == "1":
            print("Par" if par(n) else "Ímpar")
        elif op == "2":
            print("Positivo" if positivo(n) else "Negativo")
        elif op == "3":
            print("Primo" if primo(n) else "Não Primo")
        elif op == "4":
            print("Perfeito" if perfeito(n) else "Não Perfeito")
        elif op == "5":
            print("Triangular" if triangular(n) else "Não Triangular")
        elif op == "6":
            n = int(input("Novo número: "))
        elif op == "0":
            break

# ---------------- Parte III ----------------

def desenhar_quadrado(car, linhas, colunas):
    print(car * colunas)
    for _ in range(linhas - 2):
        print(car + " " * (colunas - 2) + car)
    print(car * colunas)

def somatorio(num):
    return sum(int(d) for d in str(abs(num)))

def inverterInteiro(num):
    return int(str(abs(num))[::-1])

def vogal(letra):
    return letra.lower() in "aeiou"

def mes(numero):
    meses = ["Janeiro","Fevereiro","Março","Abril","Maio","Junho",
             "Julho","Agosto","Setembro","Outubro","Novembro","Dezembro"]
    if 1 <= numero <= 12:
        return meses[numero-1]
    return None

# ---------------- Parte IV ----------------

import math

def area_terreno():
    forma = input("Forma (quadrado/retangulo/circular): ").lower()
    if forma == "quadrado":
        l = float(input("Lado: "))
        area = l * l
    elif forma == "retangulo":
        c = float(input("Comprimento: "))
        l = float(input("Largura: "))
        area = c * l
    elif forma == "circular":
        r = float(input("Raio: "))
        area = math.pi * r * r
    else:
        return

    preco = float(input("Preço do terreno: "))
    tipo = input("Tipologia (URBANO/URBANIZAVEL/RUSTICO): ").upper()

    valor_m2 = preco / area
    print("€/m2:", valor_m2)

# ---------------- Parte V ----------------

def maior(lista):
    return max(lista)

def menor(lista):
    return min(lista)

def crescente(lista):
    return lista == sorted(lista)
