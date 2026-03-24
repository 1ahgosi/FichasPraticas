# Programa Python para contar números em intervalos de 25.

def contar_numeros_em_intervalos():
    # Inicializa um dicionário (ou variáveis separadas) para armazenar a contagem de cada intervalo.
    contadores = {
        "[0, 25]": 0,
        "[26, 50]": 0,
        "[51, 75]": 0,
        "[76, 100]": 0,
        "Outros": 0  # Para números positivos > 100
    }

    total_lidos = 0

    print("--- Contador de Intervalos ---")
    print("Digite números inteiros positivos.")
    print("Digite um número negativo para encerrar a entrada de dados.")

    # Loop infinito que só será quebrado pelo número negativo
    while True:
        try:
            # 1. Leitura do número
            entrada = input(f"Digite o número {total_lidos + 1}: ")
            numero = int(entrada)

            # 2. Condição de Parada
            if numero < 0:
                print("\nNúmero negativo lido. Encerrando a entrada de dados.")
                break  # Sai do loop while

            # 3. Processamento (Contagem) - Apenas números positivos

            # A verificação deve ser feita para intervalos fechados (inclusivos)

            if 0 <= numero <= 25:
                contadores["[0, 25]"] += 1
            elif 26 <= numero <= 50:
                contadores["[26, 50]"] += 1
            elif 51 <= numero <= 75:
                contadores["[51, 75]"] += 1
            elif 76 <= numero <= 100:
                contadores["[76, 100]"] += 1
            else:
                # O problema pede números positivos. Se for positivo e não estiver nos intervalos, é 'Outros'.
                contadores["Outros"] += 1

            total_lidos += 1

        except ValueError:
            print("Entrada inválida. Por favor, digite um número inteiro.")
            continue  # Volta ao início do loop

    # 4. Impressão dos Resultados
    print("\n--- Resultados Finais da Contagem ---")

    if total_lidos == 0:
        print("Nenhum número positivo foi inserido para contagem.")
        return

    print(f"Total de números positivos lidos: {total_lidos}")
    print("-" * 35)
    print(f"Intervalo [0, 25]:    {contadores['[0, 25]']} ocorrências")
    print(f"Intervalo [26, 50]:   {contadores['[26, 50]']} ocorrências")
    print(f"Intervalo [51, 75]:   {contadores['[51, 75]']} ocorrências")
    print(f"Intervalo [76, 100]:  {contadores['[76, 100]']} ocorrências")

    # Se desejar, pode-se imprimir o contador de 'Outros'
    # if contadores["Outros"] > 0:
    #     print(f"Números > 100:        {contadores['Outros']} ocorrências")


# Executa a função principal
contar_numeros_em_intervalos()