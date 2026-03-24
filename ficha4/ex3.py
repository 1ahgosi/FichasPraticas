# Solicita um número ao utilizador
num = int(input("Digite um número: "))

print(f"Divisores de {num}:")
for i in range(1, num + 1):
    if num % i == 0:  # verifica se 'i' é divisor de 'num'
        print(i)
