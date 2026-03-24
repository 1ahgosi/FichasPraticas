# Programa Python que lê um número inteiro e imprime os 5 anteriores e os 5 seguintes.

def imprimir_vizinhos():
    # 1. Leitura do número inteiro
    while True:
        try:
            # Solicita o número
            numero_central = int(input("Por favor, digite um número inteiro: "))
            break  # Sai do loop se a entrada for válida
        except ValueError:
            print("Erro: Entrada inválida. Por favor, digite APENAS um número inteiro válido.")

    # 2. Cálculo dos limites

    # O primeiro número a ser impresso é o número central - 5
    inicio_anterior = numero_central - 5

    # O último número a ser impresso é o número central + 5
    fim_posterior = numero_central + 5

    # Lista para armazenar os números a serem impressos
    numeros_a_imprimir = []

    # 3. Gerando os 5 anteriores (de numero_central - 5 até numero_central - 1)
    # range(inicio_anterior, numero_central) vai de (numero_central - 5) até (numero_central - 1)
    for i in range(inicio_anterior, numero_central):
        numeros_a_imprimir.append(i)

    # 4. Gerando os 5 seguintes (de numero_central + 1 até numero_central + 5)
    # range(numero_central + 1, fim_posterior + 1)
    # O + 1 no final é para incluir o último número (numero_central + 5)
    for i in range(numero_central + 1, fim_posterior + 1):
        numeros_a_imprimir.append(i)

    # 5. Impressão do resultado formatado (em uma única linha)
    print(f"\nO número central é: {numero_central}")
    print("Os 5 anteriores e os 5 seguintes são:")

    # A função join() e map(str, ...) é usada para concatenar os elementos da lista em uma única string,
    # separados por espaço.
    print(" ".join(map(str, numeros_a_imprimir)))


# Executa a função principal
imprimir_vizinhos()