def ordenar_e_apresentar():
    """
    Lê dois valores numéricos, determina qual é o menor e o maior,
    e os apresenta nessa ordem.
    """
    print("Por favor, introduza dois valores numéricos.")

    # Loop para garantir a leitura do primeiro valor
    while True:
        try:
            valor1 = float(input("Introduza o primeiro valor: "))
            break
        except ValueError:
            print("Entrada inválida. Por favor, insira um valor numérico.")

    # Loop para garantir a leitura do segundo valor
    while True:
        try:
            valor2 = float(input("Introduza o segundo valor: "))
            break
        except ValueError:
            print("Entrada inválida. Por favor, insira um valor numérico.")

    # --- Lógica de Comparação e Apresentação ---

    # Método 1: Usando if/else (a forma mais fundamental)
    # if valor1 < valor2:
    #     menor = valor1
    #     maior = valor2
    # else:
    #     menor = valor2
    #     maior = valor1

    # Método 2: Usando as funções embutidas min() e max() (a forma mais "Pythonica")
    menor = min(valor1, valor2)
    maior = max(valor1, valor2)

    # Apresentação do resultado
    print("\n" + "=" * 30)
    print(f"Os valores ordenados (Menor -> Maior) são:")
    print(f"Menor: {menor}")
    print(f"Maior: {maior}")
    print("=" * 30)

# Executa a função principal
if __name__ == "__main__":
    ordenar_e_apresentar()