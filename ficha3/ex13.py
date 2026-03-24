# Programa Python para imprimir os múltiplos de 5 em um intervalo lido.

def imprimir_multiplos_de_cinco():
    # 1. Leitura dos dois números inteiros (Início e Fim)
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

    # 2. Determina a ordem correta do intervalo (menor e maior)
    # Isso garante que o loop sempre itere na direção correta.
    menor = min(inicio, fim)
    maior = max(inicio, fim)

    print(f"\n--- Múltiplos de 5 no intervalo [{menor}, {maior}] ---")

    # Lista para armazenar os múltiplos de 5 encontrados
    multiplos_encontrados = []

    # 3. Itera sobre o intervalo e verifica a condição de múltiplo de 5

    # range(menor, maior + 1) garante que a iteração vá do menor até o maior, inclusive.
    for numero in range(menor, maior + 1):
        # Um número é múltiplo de 5 se o resto da sua divisão por 5 for 0.
        if numero % 5 == 0:
            multiplos_encontrados.append(str(numero))

    # 4. Imprime o resultado
    if multiplos_encontrados:
        # Imprime todos os múltiplos encontrados em uma única linha
        print("Múltiplos de 5: " + " ".join(multiplos_encontrados))
    else:
        print("Não foram encontrados múltiplos de 5 neste intervalo.")


# Executa a função principal
imprimir_multiplos_de_cinco()