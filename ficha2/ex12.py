def programa_menu():
    """
    Exibe um menu de opções (Criar, Atualizar, Eliminar, Sair) e processa
    a escolha do utilizador até que a opção 'Sair' seja selecionada.
    """
    opcao = None

    # Loop principal do menu
    while opcao != '4':
        # 1. Apresentação do Menu
        print("\n--- Menu de Opções ---")
        print("1. Criar")
        print("2. Atualizar")
        print("3. Eliminar")
        print("4. Sair")
        print("----------------------")

        # 2. Leitura da Opção
        # Leitura da opção como string para facilitar a comparação com os caracteres '1', '2', '3', '4'
        opcao = input("Escolha uma opção (1-4): ").strip()

        # 3. Processamento da Opção
        if opcao == '1':
            print("\n>> Opção selecionada: 1. Criar")
        elif opcao == '2':
            print("\n>> Opção selecionada: 2. Atualizar")
        elif opcao == '3':
            print("\n>> Opção selecionada: 3. Eliminar")
        elif opcao == '4':
            # Opção Sair. O loop terminará na próxima verificação 'while opcao != '4''
            print("\n>> A sair do programa. Até breve!")
        else:
            # Opção Inválida
            print(f"\nERRO: Opção '{opcao}' inválida. Por favor, escolha um número entre 1 e 4.")


# Executa a função principal
if __name__ == "__main__":
    programa_menu()