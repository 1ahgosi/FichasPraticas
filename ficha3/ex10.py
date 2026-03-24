# Programa Python que lê um número N e imprime os números pares de 2 até N.

def imprimir_pares_ate_n():
    # 1. Leitura do número inteiro (N)
    while True:
        try:
            # Solicita o número limite
            numero_limite = int(input("Por favor, digite um número inteiro (maior que 2): "))

            # Validação simples conforme a suposição do problema
            if numero_limite < 2:
                print("Por favor, digite um número maior ou igual a 2.")
                continue  # Pede a entrada novamente

            break  # Sai do loop se a entrada for válida
        except ValueError:
            print("Erro: Entrada inválida. Por favor, digite um número inteiro válido.")

    # 2. Impressão dos números pares
    print(f"\nNúmeros pares de 2 até {numero_limite}:")

    # A função range(início, fim, passo) é a maneira mais eficiente.
    # - Início: 2 (o primeiro par)
    # - Fim: numero_limite + 1 (para incluir o numero_limite, caso seja par)
    # - Passo: 2 (para garantir que apenas pares sejam gerados)

    for numero in range(2, numero_limite + 1, 2):
        print(numero)


# Executa a função principal
imprimir_pares_ate_n()