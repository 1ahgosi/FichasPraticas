def simular_transacao_bancaria():
    """
    Solicita o saldo inicial e o montante da transação, verifica se o saldo final
    permanece positivo e exibe o resultado da operação e o novo saldo.
    """
    print("--- Simulação de Transação Bancária ---")

    # 1. Leitura do Saldo Inicial
    try:
        saldo_inicial = float(input("Digite o saldo atual da conta bancária: "))
    except ValueError:
        print("\nERRO: Por favor, digite um valor numérico válido para o saldo.")
        return

    # 2. Leitura do Montante da Transação
    try:
        # Montante positivo para crédito, negativo para débito
        montante_transacao = float(input("Digite o montante a creditar (positivo) ou debitar (negativo): "))
    except ValueError:
        print("\nERRO: Por favor, digite um valor numérico válido para o montante.")
        return

    # 3. Cálculo do Saldo Final
    saldo_final = saldo_inicial + montante_transacao

    # 4. Verificação da Validade da Operação
    print("\n--- Resultado da Operação ---")

    if saldo_final >= 0:
        # A operação é válida
        print("ESTADO: Operação VÁLIDA. O saldo final mantém-se positivo.")
    else:
        # A operação torna o saldo negativo (descoberto)
        print("ESTADO: Operação INVÁLIDA. O saldo final ficaria negativo após esta transação.")

    # 5. Apresentação do Novo Saldo (ou Saldo Projetado)
    print("-" * 30)
    print(f"Saldo Inicial: {saldo_inicial:.2f}€") # Formata com 2 casas decimais
    print(f"Transação: {montante_transacao:+.2f}€") # O '+' garante que o sinal é sempre exibido
    print(f"Novo Saldo: {saldo_final:.2f}€")
    print("-" * 30)

# Executa a função principal
if __name__ == "__main__":
    simular_transacao_bancaria()