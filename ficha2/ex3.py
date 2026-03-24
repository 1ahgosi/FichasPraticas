def calcular_imposto_progressivo(salario_anual):
    """
    Determina o montante de imposto a pagar sobre um salário anual
    usando um sistema de taxas progressivas por faixas.

    Args:
        salario_anual (float): O valor do salário anual em euros (€).

    Returns:
        float: O montante total de imposto a pagar em euros (€).
    """

    # As faixas e taxas são definidas de forma estruturada: (Limite Superior, Taxa)
    # A taxa aplica-se ao montante que *cai* nesta faixa.
    faixas = [
        (15000.00, 0.20),  # a) Salário até 15.000€ (paga 20%)
        (20000.00, 0.30),  # b) De 15.000€ a 20.000€ (o excesso paga 30%)
        (25000.00, 0.35)   # c) De 20.000€ a 25.000€ (o excesso paga 35%)
    ]
    taxa_excedente = 0.40  # d) Salário superior a 25.000€ (paga 40%)

    imposto_total = 0.0
    montante_tributavel = salario_anual
    limite_inferior = 0.0

    if salario_anual <= 0:
        return 0.0

    # 1. Processar as faixas com limite superior
    for limite_superior, taxa in faixas:
        if montante_tributavel > limite_inferior:
            # Calcular o valor que está nesta faixa
            valor_na_faixa = min(montante_tributavel, limite_superior) - limite_inferior

            # O imposto é calculado apenas sobre o valor que cai nesta faixa
            imposto_faixa = valor_na_faixa * taxa
            imposto_total += imposto_faixa

            # Atualizar o limite inferior para a próxima iteração
            limite_inferior = limite_superior

            # Se o salário for menor ou igual ao limite superior da faixa,
            # não há mais imposto a calcular.
            if salario_anual <= limite_superior:
                return imposto_total

    # 2. Processar o excedente (Acima de 25.000€)
    if salario_anual > limite_inferior:
        # O limite_inferior agora é 25000.00
        excedente = salario_anual - limite_inferior
        imposto_excedente = excedente * taxa_excedente
        imposto_total += imposto_excedente

    return imposto_total

# --- Leitura do Salário e Execução ---

def main():
    """Função principal para ler a entrada e mostrar o resultado."""
    while True:
        try:
            # Pede ao utilizador para inserir o salário anual
            salario_str = input("Introduza o salário anual em euros (€): ")
            salario = float(salario_str)

            if salario < 0:
                print("O salário não pode ser negativo. Por favor, tente novamente.")
                continue

            # Calcula o imposto
            imposto_a_pagar = calcular_imposto_progressivo(salario)

            # Formata e imprime o resultado
            print("-" * 40)
            print(f"Salário Anual Lido: {salario:,.2f} €")
            print(f"Montante de Imposto a Pagar (Progressivo): {imposto_a_pagar:,.2f} €")
            print("-" * 40)
            break

        except ValueError:
            print("Entrada inválida. Por favor, insira um valor numérico para o salário.")
        except Exception as e:
            print(f"Ocorreu um erro inesperado: {e}")
            break

# Executa a função principal quando o script é corrido
if __name__ == "__main__":
    main()