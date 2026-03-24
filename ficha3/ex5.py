# Programa Python que lê um número inteiro (x) e uma mensagem,
# e imprime a mensagem x vezes.

def repetir_mensagem():
    # 1. Leitura do número inteiro (x)
    while True:
        try:
            # Solicita o número de repetições
            x = int(input("Por favor, digite um número inteiro (quantas vezes a mensagem deve ser repetida): "))

            # Garante que o número não seja negativo, pois não faz sentido repetir -x vezes.
            if x < 0:
                print("Por favor, digite um número inteiro não negativo.")
                continue  # Volta ao início do loop
            break  # Sai do loop se a entrada for válida
        except ValueError:
            print("Erro: Entrada inválida. Por favor, digite um número inteiro válido.")

    # 2. Leitura da mensagem
    mensagem = input("Agora, digite a mensagem a ser repetida: ")

    # 3. Impressão da mensagem x vezes
    print(f"\n--- Imprimindo a mensagem {x} vezes ---")

    # Opção A: Usando um loop 'for' (Abordagem tradicional)
    # for _ in range(x):
    #     print(mensagem)

    # Opção B: Usando a multiplicação de strings (Mais Pythonica e concisa)
    # A multiplicação de uma string por um inteiro a repete esse número de vezes.
    # Usamos o separador '\n' para garantir que cada repetição fique em uma nova linha.
    if x > 0:
        print((mensagem + "\n") * x, end="")
    elif x == 0:
        print("O número de repetições é 0. Nenhuma mensagem será impressa.")


# Executa a função principal
repetir_mensagem()