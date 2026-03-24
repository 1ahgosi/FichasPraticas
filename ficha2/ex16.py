def decompor_notas_euro():
    """
    Lê um valor em euros (múltiplo de 5) e calcula o menor número possível
    de notas (200, 100, 50, 20, 10, 5) para o valor, exibindo o resultado.
    """
    print("--- Decomposição de Valor em Notas de Euro ---")

    # Notas disponíveis, em ordem decrescente para garantir o menor número de notas
    notas = [200, 100, 50, 20, 10, 5]

    # 1. Leitura e validação do valor
    while True:
        try:
            valor = int(input("Digite o valor em euros (múltiplo de 5): "))

            if valor <= 0:
                print("ERRO: O valor deve ser positivo.")
            elif valor % 5 != 0:
                print("ERRO: O valor deve ser um múltiplo de 5.")
            else:
                break  # Sai do loop se a entrada for válida
        except ValueError:
            print("ERRO: Por favor, digite um número inteiro.")

    # 2. Cálculo da decomposição

    valor_restante = valor
    relacao_notas = {}  # Dicionário para armazenar a contagem de cada nota

    for nota in notas:
        # Calcula quantas notas deste tipo são necessárias
        quantidade = valor_restante // nota

        if quantidade > 0:
            # Armazena a quantidade no dicionário
            relacao_notas[nota] = quantidade

            # Atualiza o valor restante para a próxima iteração
            valor_restante = valor_restante % nota

    # O valor_restante deve ser 0 se a lógica estiver correta, já que 5 é a menor nota.

    # 3. Apresentação do Resultado

    print("\n--- Resultado da Decomposição ---")
    print(f"Valor lido: {valor}€")
    print("\nRelacão de notas necessárias (menor número possível):")

    total_notas = 0

    # Itera sobre o dicionário para imprimir as quantidades
    for nota, quantidade in relacao_notas.items():
        print(f"  {quantidade} nota(s) de {nota}€")
        total_notas += quantidade

    print(f"\nTotal de notas utilizadas: {total_notas}")
    print("-" * 35)


# Executa a função principal
if __name__ == "__main__":
    decompor_notas_euro()