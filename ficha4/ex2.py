soma = 0

for i in range(11, 52):
    if i % 2 != 0:  # verifica se o número é ímpar
        print(i)
        soma += i

print("Somatório dos números ímpares:", soma)
    