# Solicita que o usuário insira três números inteiros
try:
    numero1 = int(input("Digite o primeiro número inteiro: "))
    numero2 = int(input("Digite o segundo número inteiro: "))
    numero3 = int(input("Digite o terceiro número inteiro: "))
except ValueError:
    print("Erro: Certifique-se de digitar apenas números inteiros.")
else:
    # Usa a função embutida min() do Python para encontrar o menor dos três números
    menor_numero = min(numero1, numero2, numero3)

    # Exibe o resultado
    print(f"\nO primeiro número é: {numero1}")
    print(f"O segundo número é: {numero2}")
    print(f"O terceiro número é: {numero3}")
    print(f"\nO menor dos três números é: {menor_numero}")