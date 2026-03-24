# Programa Python para calcular a média de uma série de números,
# parando a entrada quando o utilizador digita -1.

def calcular_media_ate_menos_um():
    # Variáveis para acumular a soma e contar a quantidade de números
    soma = 0
    contador = 0

    print("--- Calculadora de Média ---")
    print("Digite um número de cada vez.")
    print("Digite -1 para terminar e calcular a média.")

    # Loop principal para pedir números
    while True:
        try:
            entrada = input(f"Digite o número {contador + 1} (ou -1 para parar): ")
            numero = int(entrada)

            # Condição de parada
            if numero == -1:
                break  # Sai do loop while

            # Se não for -1, acumula o número e incrementa o contador
            soma += numero
            contador += 1

        except ValueError:
            # Tratamento de erro se o usuário digitar algo que não é um número inteiro
            print("Entrada inválida. Por favor, digite um número inteiro.")
            continue  # Volta ao início do loop

    # Após sair do loop, calcula a média
    print("\n------------------------------")

    # Verifica se algum número foi introduzido (excluindo o -1)
    if contador > 0:
        media = soma / contador

        print(f"Número de valores introduzidos (excluindo o -1): {contador}")
        print(f"Soma total dos valores: {soma}")
        print(f"A média dos números introduzidos é: {media:.2f}")  # Formata para 2 casas decimais
    else:
        print("Nenhum número foi introduzido para o cálculo da média.")


# Executa a função principal
calcular_media_ate_menos_um()