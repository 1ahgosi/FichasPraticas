def calcular_imposto(salario_anual):
    """
    Determina o montante de imposto a pagar sobre um salário anual.

    Args:
        salario_anual (float): O valor do salário anual em euros (€).

    Returns:
        float: O montante total de imposto a pagar em euros (€).
    """

    limite_a = 15000.00
    taxa_a = 0.20  # 20%
    taxa_b = 0.30  # 30%

    if salario_anual <= 0:
        # Salário não positivo (assumindo que 0 ou negativo não deve pagar imposto,
        # ou é um valor inválido, dependendo da regra de negócio mais estrita).
        # Aqui assumimos 0 imposto para simplificar.
        return 0.00
    elif salario_anual <= limite_a:
        # a) Salário até 15.000€ inclusive paga taxa de 20% sobre o total
        imposto = salario_anual * taxa_a
        return imposto
    else:
        # b) Salário superior a 15.000€ paga taxa de 30% sobre o total
        # Nota: Pela regra dada ("Salário superior a 15.000€ paga taxa de 30%"),
        # o imposto é calculado sobre o valor total. Se as taxas fossem
        # progressivas (ex: 20% nos primeiros 15k e 30% no excedente), o cálculo
        # seria diferente. Usamos a regra tal como está no enunciado.
        imposto = salario_anual * taxa_b
        return imposto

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
                continue  # Volta ao início do loop

            # Calcula o imposto
            imposto_a_pagar = calcular_imposto(salario)

            # Formata e imprime o resultado
            print(f"\nSalário Anual Lido: {salario:,.2f} €")
            print(f"Montante de Imposto a Pagar: {imposto_a_pagar:,.2f} €")
            break  # Sai do loop se a entrada for válida

        except ValueError:
            # Captura erro se o input não for um número
            print("Entrada inválida. Por favor, insira um valor numérico para o salário.")
        except Exception as e:
            # Captura outros erros inesperados
            print(f"Ocorreu um erro inesperado: {e}")
            break

# Executa a função principal quando o script é corrido
if __name__ == "__main__":
    main()

# --- Exemplos de Teste (opcional, para demonstrar a função) ---
# print(f"\nTeste 1 (15000): {calcular_imposto(15000.00):.2f} € (Esperado: 3000.00)")
# print(f"Teste 2 (10000): {calcular_imposto(10000.00):.2f} € (Esperado: 2000.00)")
# print(f"Teste 3 (15000.01): {calcular_imposto(15000.01):.2f} € (Esperado: 4500.00)")
# print(f"Teste 4 (20000): {calcular_imposto(20000.00):.2f} € (Esperado: 6000.00)")