# Programa Python que lê um número inteiro e imprime a sequência de 0 até ele.

try:
    # 1. Solicita e lê o número inteiro do usuário
    # A função input() lê a entrada como uma string
    # A função int() tenta converter essa string para um inteiro
    numero_limite = int(input("Por favor, digite um número inteiro: "))

    # 2. Imprime a sequência de 0 até o número_limite
    print(f"\nImprimindo números de 0 até {numero_limite}:")

    # A função range(inicio, fim) gera números.
    # Para incluir o 'numero_limite', precisamos usar (numero_limite + 1) como 'fim'.

    if numero_limite >= 0:
        # Se o número for positivo (ou zero), contamos para frente
        for i in range(0, numero_limite + 1):
            print(i)
    else:
        # Se o número for negativo, contamos para trás
        # range(inicio, fim, passo)
        # O 'fim' deve ser -1 para incluir o 0
        for i in range(0, numero_limite - 1, -1):
            print(i)

except ValueError:
    # Captura o erro se o usuário digitar algo que não é um número inteiro
    print("Erro: Entrada inválida. Por favor, digite um número inteiro válido.")
except Exception as e:
    # Captura qualquer outro erro inesperado
    print(f"Ocorreu um erro inesperado: {e}")