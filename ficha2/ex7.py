def verificar_par_impar():
    """
    Lê um número inteiro e apresenta se é par ou ímpar.
    """
    while True:
        try:
            # Solicita a entrada do usuário
            numero_str = input("Introduza um número inteiro: ")

            # Converte a entrada para um número inteiro
            numero = int(numero_str)

            # --- Lógica para verificar par/ímpar ---
            # Um número é par se o resto da divisão por 2 for 0.
            # O operador módulo (%) calcula o resto.

            if numero % 2 == 0:
                resultado = "PAR"
            else:
                resultado = "ÍMPAR"

            # Apresenta o resultado
            print("\n" + "=" * 30)
            print(f"O número introduzido é: {numero}")
            print(f"Resultado: É {resultado}")
            print("=" * 30)

            break  # Sai do loop se a entrada for válida

        except ValueError:
            # Captura o erro se a entrada não puder ser convertida para um inteiro
            print("Entrada inválida. Por favor, insira um número inteiro.")
        except Exception as e:
            # Captura outros erros inesperados
            print(f"Ocorreu um erro inesperado: {e}")
            break


# Executa a função principal
if __name__ == "__main__":
    verificar_par_impar()