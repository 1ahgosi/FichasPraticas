# Programa Python para calcular o fatorial de um número inteiro não-negativo (n) usando o ciclo while.

def calcular_fatorial_while():
    # 1. Leitura e validação do número inteiro não-negativo (n)
    while True:
        try:
            n = int(input("Por favor, digite um número inteiro não-negativo para calcular o fatorial: "))

            if n < 0:
                print("O fatorial só é definido para números não-negativos. Tente novamente.")
                continue

            break  # Sai do loop se a entrada for válida
        except ValueError:
            print("Entrada inválida. Por favor, digite um número inteiro.")

    # 2. Casos Especiais: Fatorial de 0 e 1
    if n == 0 or n == 1:
        fatorial = 1
        print(f"\nO Fatorial de {n} ({n}!) é: {fatorial}")
        print(f"Cálculo: 1")
        return

    # 3. Cálculo do Fatorial para n > 1

    # Inicializa o resultado do fatorial
    fatorial = 1
    # Inicializa o contador para o ciclo while
    contador = n

    # String para exibir o processo de cálculo (ex: 5x4x3x2x1)
    calculo_str = ""

    # Ciclo while: Repete enquanto o contador for maior que 0
    while contador >= 1:

        # Multiplica o fatorial acumulado pelo contador
        fatorial *= contador

        # Constrói a string de cálculo
        if contador > 1:
            calculo_str += str(contador) + "x"
        else:
            calculo_str += str(contador)  # O último número não leva 'x'

        # Decrementa o contador
        contador -= 1

    # 4. Impressão dos Resultados
    print(f"\nO Fatorial de {n} ({n}!) é: {fatorial}")
    print(f"Cálculo: {calculo_str} = {fatorial}")


# Executa a função principal
calcular_fatorial_while()