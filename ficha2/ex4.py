def calcular_pontos_formula1(lugar):
    """
    Calcula os pontos ganhos por um piloto na Fórmula 1 com base no seu lugar.

    Args:
        lugar (int): O lugar em que o piloto terminou a corrida.

    Returns:
        int: Os pontos ganhos. Retorna 0 se o lugar não pontuar.
    """
    # Dicionário que mapeia o lugar (chave) aos pontos (valor)
    tabela_pontos = {
        1: 10,  # 1o Lugar
        2: 8,   # 2o Lugar
        3: 6,   # 3o Lugar
        4: 5,   # 4o Lugar
        5: 4,   # 5o Lugar
        6: 3,   # 6o Lugar
        7: 2,   # 7o Lugar
        8: 1    # 8o Lugar
    }

    # Usa o método .get() do dicionário.
    # Se 'lugar' estiver nas chaves, retorna os pontos.
    # Se 'lugar' não estiver nas chaves (ex: 9º lugar), retorna 0 (valor padrão).
    pontos = tabela_pontos.get(lugar, 0)

    return pontos

# --- Leitura da Entrada e Execução ---

def main():
    """Função principal para ler a entrada e mostrar o resultado."""
    while True:
        try:
            # Pede ao utilizador para inserir o lugar
            lugar_str = input("Introduza o lugar em que o piloto terminou (1, 2, 3, etc.): ")

            # Tenta converter a entrada para um número inteiro
            lugar = int(lugar_str)

            if lugar <= 0:
                print("O lugar deve ser um número inteiro positivo (1 ou superior). Por favor, tente novamente.")
                continue

            # Calcula os pontos
            pontos_ganhos = calcular_pontos_formula1(lugar)

            # Imprime o resultado
            print("-" * 30)
            if pontos_ganhos > 0:
                print(f"O piloto que terminou em {lugar}º lugar ganhou {pontos_ganhos} pontos.")
            else:
                print(f"O piloto que terminou em {lugar}º lugar não ganhou pontos.")
            print("-" * 30)
            break  # Sai do loop se a entrada for válida

        except ValueError:
            # Captura erro se o input não for um número inteiro válido
            print("Entrada inválida. Por favor, insira um número inteiro para o lugar.")
        except Exception as e:
            # Captura outros erros inesperados
            print(f"Ocorreu um erro inesperado: {e}")
            break

# Executa a função principal
if __name__ == "__main__":
    main()