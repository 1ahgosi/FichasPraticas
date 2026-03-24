def conversor_horario():
    """
    Lê a hora e o minuto no formato de 24 horas e imprime no formato de 12 horas (AM/PM).
    """
    print("--- Conversor de Horário 24h para 12h (AM/PM) ---")

    # 1. Leitura da Hora (24h)
    try:
        hora_24 = int(input("Digite a hora (0 a 23): "))
        if not (0 <= hora_24 <= 23):
            print("\nERRO: A hora deve ser um número inteiro entre 0 e 23.")
            return
    except ValueError:
        print("\nERRO: A hora deve ser um número inteiro.")
        return

    # 2. Leitura dos Minutos
    try:
        minuto = int(input("Digite os minutos (0 a 59): "))
        if not (0 <= minuto <= 59):
            print("\nERRO: Os minutos devem ser um número inteiro entre 0 e 59.")
            return
    except ValueError:
        print("\nERRO: Os minutos devem ser um número inteiro.")
        return

    # 3. Conversão para o formato 12h (AM/PM)

    # Determina o sufixo (AM ou PM)
    if 0 <= hora_24 < 12:
        sufixo = "AM"
    else:
        sufixo = "PM"

    # Converte a hora
    if hora_24 == 0:
        # Meia-noite (00:xx) torna-se 12:xx AM
        hora_12 = 12
    elif hora_24 == 12:
        # Meio-dia (12:xx) torna-se 12:xx PM
        hora_12 = 12
    elif hora_24 > 12:
        # Horas da tarde/noite (13 a 23) subtraem 12
        hora_12 = hora_24 - 12
    else:
        # Horas da manhã (1 a 11) permanecem as mesmas
        hora_12 = hora_24

    # 4. Impressão do Resultado

    # Formata os minutos para garantir que tenham dois dígitos (ex: 5 se torna 05)
    minuto_formatado = f"{minuto:02d}"

    print("\n--- Resultado da Conversão ---")
    print(f"Horário 24h Lido: {hora_24}:{minuto_formatado}")
    print(f"Resultado: {hora_12} {minuto_formatado} {sufixo}")


# Executa a função principal
if __name__ == "__main__":
    conversor_horario()