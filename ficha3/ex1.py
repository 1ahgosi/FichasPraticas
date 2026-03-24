# Programa Python para imprimir números de 1 a 250

# O loop 'for' é usado para iterar sobre o intervalo.
# A função 'range(início, fim)' gera números inteiros.
# Para incluir o 250, o 'fim' deve ser 251,
# pois 'range' vai até (fim - 1).
for numero in range(1, 251):
    print(numero)

# Alternativamente, para imprimir todos na mesma linha, separados por vírgula:
# print(*range(1, 251), sep=', ')