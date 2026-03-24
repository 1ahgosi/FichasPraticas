# Programa Python para imprimir números de 1 a 100 e calcular a sua soma.

# Variável para armazenar o somatório
somatorio = 0

print("--- Imprimindo os números de 1 a 100 ---")

# 1. Loop para iterar de 1 a 100
# Usamos range(1, 101) para incluir o 100
for numero in range(1, 101):
    # Imprime o número atual
    print(numero)

    # Acumula o número atual no somatório
    somatorio = somatorio + numero
    # Alternativamente, a forma mais curta: somatorio += numero

print("---------------------------------------")

# 2. Imprime o valor final do somatório

# Opção A: Usando a variável calculada no loop
print(f"O valor do somatório dos números de 1 a 100 é: {somatorio}")

# ----------------------------------------------------------------------
# Opção B (Apenas para fins de comparação/curiosidade):
# Cálculo da soma usando a fórmula de progressão aritmética (Fórmula de Gauss)
# S = n * (a1 + an) / 2
# n = 100 (quantidade de números)
# a1 = 1 (primeiro número)
# an = 100 (último número)
# soma_gauss = 100 * (1 + 100) / 2
# print(f"(Verificação via fórmula: {soma_gauss})")

# Opção C (Mais Pythonica, usando a função sum() e range())
# soma_pythonica = sum(range(1, 101))
# print(f"(Verificação via função sum(): {soma_pythonica})")