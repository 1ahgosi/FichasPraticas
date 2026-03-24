# Programa Python que lê um limite e um incremento (salto) e imprime a sequência numérica.

def imprimir_sequencia_com_salto():
    # 1. Leitura do Limite e Salto com tratamento de erros

    while True:
        try:
            # Leitura do limite
            limite = int(input("Digite o número inteiro do LIMITE (maior que 0): "))

            # Validação: limite deve ser > 0
            if limite <= 0:
                print("O limite deve ser maior que zero. Tente novamente.")
                continue

            # Leitura do incremento (salto)
            salto = int(input("Digite o número inteiro do SALTO/INCREMENTO (maior que 0): "))

            # Validação: salto deve ser > 0
            if salto <= 0:
                print("O salto deve ser maior que zero. Tente novamente.")
                continue

            break  # Sai do loop se ambas as entradas forem válidas e positivas
        except ValueError:
            print("Erro: Entrada inválida. Por favor, digite APENAS números inteiros.")

    # 2. Impressão da sequência

    print(f"\n--- Sequência de 0 até {limite} (Salto: {salto}) ---")

    # A função range(início, fim, passo) é ideal para este problema:
    # - Início: 0
    # - Fim: limite + 1 (para incluir o 'limite' se ele for alcançável com o 'salto')
    # - Passo: salto

    numeros_sequencia = []
    for numero in range(0, limite + 1, salto):
        numeros_sequencia.append(str(numero))  # Adiciona o número convertido para string

    # Imprime todos os números na mesma linha, separados por espaço
    print(" ".join(numeros_sequencia))


# Executa a função principal
imprimir_sequencia_com_salto()