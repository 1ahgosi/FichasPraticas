# Programa Python que lê o início e o fim de um intervalo e imprime os números dentro dele.

def imprimir_intervalo():
    # 1. Leitura dos dois números inteiros
    while True:
        try:
            inicio_str = input("Por favor, digite o número inteiro de INÍCIO do intervalo: ")
            fim_str = input("Agora, digite o número inteiro de FIM do intervalo: ")

            # Converte as entradas para inteiros
            inicio = int(inicio_str)
            fim = int(fim_str)
            break  # Sai do loop se a conversão for bem-sucedida
        except ValueError:
            print("Erro: Entrada inválida. Por favor, digite APENAS números inteiros válidos.")

    # 2. Determina a ordem correta para o intervalo
    # Usamos min() e max() para garantir que a iteração seja sempre do menor para o maior.

    # Se 'inicio' for menor ou igual a 'fim'
    if inicio <= fim:
        menor = inicio
        maior = fim
        passo = 1
        print(f"\nImprimindo números de {menor} até {maior}:")
    # Se 'inicio' for maior que 'fim' (contagem regressiva)
    else:
        menor = fim
        maior = inicio
        passo = -1  # Se quisermos imprimir na ordem de entrada, usaríamos passo -1 e range(inicio, fim - 1, -1)
        # No entanto, a forma mais comum é sempre imprimir do menor para o maior:
        print(f"\nImprimindo números de {menor} até {maior} (ordem crescente, independente da entrada):")
        # Se você quiser imprimir na ordem de entrada (regressiva):
        # for numero in range(inicio, fim - 1, -1):
        #     print(numero)
        # return

    # 3. Imprime os números no intervalo (do menor para o maior, inclusivo)
    # Adicionamos 1 a 'maior' porque a função range() exclui o limite superior.
    for numero in range(menor, maior + 1, passo):
        print(numero)


# Executa a função principal
imprimir_intervalo()