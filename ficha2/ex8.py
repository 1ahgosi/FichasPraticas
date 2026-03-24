def calcular_media_e_verificar_aprovacao():
    """
    Lê três notas (0-20), calcula a média ponderada e verifica a aprovação (> 9.5).
    Ponderações: N1: 25%, N2: 35%, N3: 40%.
    """

    # Ponderações
    PESO_N1 = 0.25
    PESO_N2 = 0.35
    PESO_N3 = 0.40
    NOTA_MINIMA_APROVACAO = 9.5

    # Lista para armazenar as notas
    notas = []

    # Funções auxiliares para leitura e validação de cada nota
    def ler_nota(nome_nota):
        while True:
            try:
                # Solicita a entrada
                nota_str = input(f"Introduza a {nome_nota} (0 a 20 valores): ")
                nota = float(nota_str)

                # Valida o intervalo [0, 20]
                if 0 <= nota <= 20:
                    return nota
                else:
                    print("A nota deve estar entre 0 e 20 valores. Por favor, tente novamente.")

            except ValueError:
                # Captura o erro se a entrada não for um número
                print("Entrada inválida. Por favor, insira um valor numérico para a nota.")

    # 1. Leitura das notas
    n1 = ler_nota("Nota 1")
    n2 = ler_nota("Nota 2")
    n3 = ler_nota("Nota 3")

    # 2. Cálculo da Média Ponderada
    # Média = (N1 * Peso1) + (N2 * Peso2) + (N3 * Peso3)
    media_ponderada = (n1 * PESO_N1) + (n2 * PESO_N2) + (n3 * PESO_N3)

    # 3. Verificação da Aprovação
    if media_ponderada > NOTA_MINIMA_APROVACAO:
        status_aprovacao = "APROVADO"
        mensagem_aprovacao = f"Parabéns! Média superior a {NOTA_MINIMA_APROVACAO}."
    else:
        status_aprovacao = "REPROVADO"
        mensagem_aprovacao = f"Média inferior ou igual a {NOTA_MINIMA_APROVACAO}. Necessita de melhorar."

    # 4. Apresentação dos Resultados
    print("\n" + "=" * 40)
    print("--- Resultado da Avaliação ---")
    print(f"Nota 1 (25%): {n1:.2f}")
    print(f"Nota 2 (35%): {n2:.2f}")
    print(f"Nota 3 (40%): {n3:.2f}")
    print("-" * 40)
    print(f"Média Final Ponderada: {media_ponderada:.2f} valores")
    print(f"Status: {status_aprovacao}")
    print(mensagem_aprovacao)
    print("=" * 40)


# Executa a função principal
if __name__ == "__main__":
    calcular_media_e_verificar_aprovacao()