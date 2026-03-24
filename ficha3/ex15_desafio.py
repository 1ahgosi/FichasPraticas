# Programa Python para calcular o fatorial de um número inteiro não-negativo (n)
# usando o ciclo while e SUBSTITUINDO a multiplicação por somas.

def multiplicar_por_soma(a, b):
    """
    Função auxiliar que calcula a multiplicação de 'a' por 'b'
    usando apenas o operador de adição (+).
    """
    resultado = 0
    # O loop se repete 'b' vezes
    i = 0
    while i < b:
        resultado += a  # Soma 'a' ao resultado 'b' vezes
        i += 1
    return resultado


def calcular_fatorial_sem_multiplicacao():
    # 1. Leitura e validação do número inteiro não-negativo (n)
    while True:
        try:
            n = int(input("Por favor, digite um número inteiro não-negativo para calcular o fatorial: "))

            if n < 0:
                print("O fatorial só é definido para números não-negativos. Tente novamente.")
                continue

            break
        except ValueError:
            print("Entrada inválida. Por favor, digite um número inteiro.")

    # 2. Casos Especiais: Fatorial de 0 e 1
    if n == 0 or n == 1:
        fatorial = 1
        print(f"\nO Fatorial de {n} ({n}!) é: {fatorial}")
        print(f"Cálculo: 1")
        return

    # 3. Cálculo do Fatorial para n > 1

    # Inicializa o resultado do fatorial (fatorial = 1)
    # Note que 1 é o valor neutro para a multiplicação/somas repetidas.
    fatorial = 1
    # Inicializa o contador para o ciclo while
    contador = n

    # String para exibir o processo de cálculo (ex: 5x4x3x2x1)
    calculo_str = ""

    # Ciclo while principal: Repete enquanto o contador for maior ou igual a 1
    while contador >= 1:

        # A multiplicação original era: fatorial *= contador
        # Agora, usamos a função auxiliar baseada em somas
        fatorial = multiplicar_por_soma(fatorial, contador)

        # Constrói a string de cálculo
        if contador > 1:
            calculo_str += str(contador) + "x"
        else:
            calculo_str += str(contador)

            # Decrementa o contador
        contador -= 1

    # 4. Impressão dos Resultados
    print(f"\nO Fatorial de {n} ({n}!) é: {fatorial}")
    print(f"Cálculo: {calculo_str} = {fatorial}")


# Executa a função principal
calcular_fatorial_sem_multiplicacao()