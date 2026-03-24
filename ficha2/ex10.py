def calculadora_simples():
    """
    Lê dois números reais, solicita a operação aritmética (+, -, *, /)
    e exibe o resultado, validando a entrada.
    """
    # 1. Leitura dos números reais
    try:
        num1 = float(input("Digite o primeiro número real: "))
        num2 = float(input("Digite o segundo número real: "))
    except ValueError:
        print("\nERRO: Por favor, insira apenas números válidos (inteiros ou decimais).")
        return # Termina a função se a entrada for inválida

    # 2. Solicitação da operação
    operacao = input("Qual operação você deseja realizar? (+, -, *, /): ")

    # 3. Realização da operação e exibição do resultado
    resultado = None

    if operacao == '+':
        resultado = num1 + num2
    elif operacao == '-':
        resultado = num1 - num2
    elif operacao == '*':
        resultado = num1 * num2
    elif operacao == '/':
        # Validação para evitar divisão por zero
        if num2 != 0:
            resultado = num1 / num2
        else:
            print("\nERRO: Não é possível dividir por zero.")
            return # Termina a função
    else:
        # Se o símbolo da operação for inválido
        print("\nERRO: Operação inválida. Por favor, use apenas '+', '-', '*' ou '/'.")
        return # Termina a função

    # 4. Apresentação do resultado
    # Se a execução chegou aqui, a operação foi válida e o resultado foi calculado
    print(f"\n--- Resultado ---")
    print(f"{num1} {operacao} {num2} = {resultado}")

# Chamada da função para executar o programa
if __name__ == "__main__":
    calculadora_simples()