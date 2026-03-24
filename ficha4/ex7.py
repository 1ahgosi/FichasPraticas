# Ler um número do utilizador
num = int(input("Digite um número: "))

# Verificar se é primo
if num <= 1:
    print(f"{num} não é um número primo.")
else:
    eh_primo = True  # assumimos que é primo até provar o contrário

    for i in range(2, int(num ** 0.5) + 1):
        if num % i == 0:
            eh_primo = False
            break

    if eh_primo:
        print(f"{num} é um número primo!")
    else:
        print(f"{num} não é um número primo.")
