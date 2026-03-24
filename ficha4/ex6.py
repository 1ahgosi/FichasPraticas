# Jogador 1 escolhe um número entre 0 e 100
valor_jogador1 = int(input("Jogador 1, escolha um número entre 0 e 100: "))

# Limpa o ecrã (opcional, apenas visual)
print("\n" * 50)
print("Agora é a vez do Jogador 2 adivinhar o número!\n")

tentativas = 0
acertou = False

while not acertou:
    tentativa = int(input("Jogador 2, tenta adivinhar o número: "))
    tentativas += 1

    if tentativa < valor_jogador1:
        print("O número é MAIOR!")
    elif tentativa > valor_jogador1:
        print("O número é MENOR!")
    else:
        print(f"🎉 Parabéns! Acertaste o número em {tentativas} tentativas!")
        acertou = True
