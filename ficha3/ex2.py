# Programa Python para imprimir números pares no intervalo de 1 a 400

# Abordagem 1: Usando o passo 2 na função range() (Mais eficiente)
# Começamos em 2 (o primeiro par) e terminamos em 401 (para incluir 400),
# usando um passo de 2.
print("Números pares (Abordagem 1 - Mais eficiente):")
for numero in range(2, 401, 2):
    print(numero)

# ----------------------------------------------------------------------
# Abordagem 2: Iterando sobre todos os números e verificando a paridade
#
# print("\nNúmeros pares (Abordagem 2 - Usando if):")
# for numero in range(1, 401):
#     # O operador '%' (módulo) retorna o resto da divisão.
#     # Se o resto da divisão por 2 for 0, o número é par.
#     if numero % 2 == 0:
#         print(numero)