# Programa Python para imprimir números ímpares no intervalo de 531 a 750

# O número 531 é ímpar, então começamos por ele.
# O número 750 é par, então 749 é o último ímpar.
# Para incluir o 750, o 'fim' deve ser 751 (pois 750 é par e não será alcançado pelo passo de 2).

# Abordagem 1: Usando o passo 2 na função range() (Mais eficiente)
# Começamos em 531 e usamos um passo de 2.
print("Números ímpares de 531 a 750:")
for numero in range(531, 751, 2):
    print(numero)

# ----------------------------------------------------------------------
# Abordagem 2: (Alternativa - Iterando sobre todos e verificando a imparidade)
#
# print("\nNúmeros ímpares (Abordagem 2 - Usando if):")
# for numero in range(531, 751):
#     # Se o resto da divisão por 2 for diferente de 0 (ou igual a 1), o número é ímpar.
#     if numero % 2 != 0:
#         print(numero)