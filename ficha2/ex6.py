def ordenar_e_apresentar_maior_menor():
    """
    Lê dois valores numéricos, determina qual é o maior e o menor,
    e os apresenta nessa ordem (Maior -> Menor).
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

    # Usando as funções embutidas max() e min() (a forma mais "Pythonica")
    maior = max(valor1, valor2)
    menor = min(valor1, valor2)

    # Apresentação do resultado
    print("\n" + "=" * 30)
    print(f"Os valores ordenados (Maior -> Menor) são:")
    print(f"Maior: {maior}")
    print(f"Menor: {menor}")
    print("=" * 30)

# Executa a função principal
if __name__ == "__main__":
    ordenar_e_apresentar_maior_menor()