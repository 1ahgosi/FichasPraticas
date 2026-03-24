# Programa Python para ler uma sequência de números e verificar se está em ordem crescente.

def verificar_ordem_crescente():
    print("--- Verificador de Ordem Crescente ---")
    print("Digite um número por linha. Aperte ENTER em uma linha vazia para terminar a sequência.")

    sequencia = []

    # 1. Leitura da Sequência
    while True:
        try:
            entrada = input("Digite um número (ou Enter para finalizar): ")

            # Condição de Parada: Linha vazia
            if entrada == "":
                break

            # Converte a entrada para inteiro
            numero = int(entrada)
            sequencia.append(numero)

        except ValueError:
            # Tratamento de erro se o usuário digitar algo que não é um número inteiro
            print("Entrada inválida. Por favor, digite um número inteiro.")
            continue  # Volta ao início do loop

    # 2. Verificação da Ordem

    tamanho = len(sequencia)

    # Casos triviais: Sequências com 0 ou 1 elemento são consideradas crescentes (ou não decrescentes)
    if tamanho <= 1:
        if tamanho == 0:
            print("\nSequência vazia. (Não pode ser avaliada como crescente ou decrescente).")
        else:
            print(f"\nSequência lida: {sequencia}")
            print("A sequência está em ordem crescente (tamanho 1).")
        return

    # Itera de 0 até o penúltimo elemento (tamanho - 2)
    for i in range(tamanho - 1):
        # Compara o elemento atual (sequencia[i]) com o próximo (sequencia[i+1])
        # Para ser estritamente crescente, sequencia[i] DEVE ser menor que sequencia[i+1]
        if sequencia[i] >= sequencia[i + 1]:
            print(f"\nSequência lida: {sequencia}")
            print(
                f"Não está em ordem crescente! Falha na posição {i + 1}: {sequencia[i]} não é menor que {sequencia[i + 1]}.")
            return  # Se encontrarmos uma falha, o programa pode parar imediatamente

    # Se o loop terminar sem encontrar nenhuma falha
    print(f"\nSequência lida: {sequencia}")
    print("A sequência está em ordem crescente.")


# Executa a função principal
verificar_ordem_crescente()