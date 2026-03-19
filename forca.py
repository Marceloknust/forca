import os

def limpar_tela():
    os.system('cls' if os.name == 'nt' else 'clear')

DESENHOS = [
    """
       -----
       |   |
           |
           |
           |
           |
    =========
    """,
    """
       -----
       |   |
       O   |
           |
           |
           |
    =========
    """,
    """
       -----
       |   |
       O   |
       |   |
           |
           |
    =========
    """,
    """
       -----
       |   |
       O   |
      /|   |
           |
           |
    =========
    """,
    """
       -----
       |   |
       O   |
      /|\\  |
           |
           |
    =========
    """,
    """
       -----
       |   |
       O   |
      /|\\  |
      /    |
           |
    =========
    """,
    """
       -----
       |   |
       O   |
      /|\\  |
      / \\  |
           |
    =========
    """
]

def jogar():
    palavra = input("Digite a palavra secreta: ").strip().upper()
    limpar_tela()

    letras_certas = set()
    letras_erradas = set()
    max_erros = len(DESENHOS) - 1

    while True:
        # Montar palavra exibida
        exibicao = " ".join(c if c in letras_certas else "_" for c in palavra)
        erros = len(letras_erradas)

        print(DESENHOS[erros])
        print(f"  Palavra: {exibicao}")
        print(f"  Letras erradas: {' '.join(sorted(letras_erradas))}")
        print()

        # Checar vitória
        if all(c in letras_certas for c in palavra):
            print("  PARABÉNS! Você acertou a palavra!")
            break

        # Checar derrota
        if erros >= max_erros:
            print(f"  ENFORCADO! A palavra era: {palavra}")
            break

        letra = input("  Chute uma letra: ").strip().upper()

        if len(letra) != 1 or not letra.isalpha():
            limpar_tela()
            print("  >>> Digite apenas UMA letra! <<<")
            continue

        if letra in letras_certas or letra in letras_erradas:
            limpar_tela()
            print("  >>> Você já tentou essa letra! <<<")
            continue

        if letra in palavra:
            letras_certas.add(letra)
        else:
            letras_erradas.add(letra)

        limpar_tela()

    print()
    if input("Jogar de novo? (s/n): ").strip().lower() == "s":
        limpar_tela()
        jogar()

if __name__ == "__main__":
    jogar()
