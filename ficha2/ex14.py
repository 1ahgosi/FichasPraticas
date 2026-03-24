def ordenar_tres_numeros_simples():
    """
    Lê três números, armazena-os em uma lista e usa a função sorted()
    para ordená-los e imprimi-los em ordem crescente.
    """
    print("--- Ordenação de Três Números ---")

    # Lista para armazenar os números
    numeros = []

    # 1. Leitura e validação dos 3 números
    for i in range(1, 4):
        while True:
            try:
                # O float permite números inteiros e decimais
                num = float(input(f"Digite o {i}º número: "))
                numeros.append(num)
                break  # Sai do loop interno (while True) se a entrada for válida
            except ValueError:
                print("ERRO: Entrada inválida. Por favor, digite um número.")

    # 2. Ordenação dos números
    # A função sorted() retorna uma nova lista com os elementos ordenados
    numeros_ordenados = sorted(numeros)

    # 3. Apresentação do resultado
    print("\n--- Resultado ---")
    print(f"Números lidos: {numeros}")
    print(f"Números em ordem crescente: {numeros_ordenados[0]}, {numeros_ordenados[1]}, {numeros_ordenados[2]}")
    # Ou de forma mais simples e direta:
    # print(f"Números em ordem crescente: {numeros_ordenados}")


# Executa a função principal
if __name__ == "__main__":
    ordenar_tres_numeros_simples()