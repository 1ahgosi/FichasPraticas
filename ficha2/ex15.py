def ordenar_numeros_por_escolha():
    """
    Lê três números, pergunta a ordem de ordenação ('C' ou 'D')
    e exibe os números na ordem escolhida.
    """
    print("--- Ordenação Personalizada de Três Números ---")

    # 1. Leitura dos 3 números
    numeros = []
    for i in range(1, 4):
        while True:
            try:
                # Permite a leitura de números reais (decimais)
                num = float(input(f"Digite o {i}º número: "))
                numeros.append(num)
                break
            except ValueError:
                print("ERRO: Entrada inválida. Por favor, digite um número válido.")

    # 2. Leitura da ordem de ordenação
    while True:
        ordem = input("Escolha a ordem: [C]rescente ou [D]ecrescente? ").upper().strip()
        if ordem in ['C', 'D']:
            break
        else:
            print("ERRO: Opção inválida. Digite apenas 'C' para crescente ou 'D' para decrescente.")

    # 3. Ordenação e apresentação do resultado

    # A função sorted() é usada. O parâmetro 'reverse=True' inverte a ordem (decrescente).
    if ordem == 'D':
        # Ordem Decrescente
        numeros_ordenados = sorted(numeros, reverse=True)
        tipo_ordem = "Decrescente"
    else:
        # Ordem Crescente (default)
        numeros_ordenados = sorted(numeros)
        tipo_ordem = "Crescente"

    # 4. Apresentação do Resultado
    print("\n--- Resultado da Ordenação ---")
    print(f"Ordem escolhida: {tipo_ordem}")
    print(f"Números originais: {numeros}")
    print(f"Números ordenados: {numeros_ordenados}")


# Executa a função principal
if __name__ == "__main__":
    ordenar_numeros_por_escolha()