import random
from colorama import init, Fore, Style

# Inicializa o colorama
init(autoreset=True)

def escolher_palavra():
    palavras = ["python", "programacao", "desenvolvedor", "computador", "algoritmo"]
    return random.choice(palavras)

def desenhar_forca(tentativas):
    estagios = [
        """
           _______
          |     |
          |     O
          |    /|\\
          |    / \\
          |
        """,
        """
           _______
          |     |
          |     O
          |    /|\\
          |    /
          |
        """,
        """
           _______
          |     |
          |     O
          |    /|\\
          |
          |
        """,
        """
           _______
          |     |
          |     O
          |    /|
          |
          |
        """,
        """
           _______
          |     |
          |     O
          |     |
          |
          |
        """,
        """
           _______
          |     |
          |     O
          |
          |
          |
        """,
        """
           _______
          |     |
          |
          |
          |
          |
        """
    ]
    print(Fore.RED + estagios[6 - tentativas])

def jogar_forca():
    palavra = escolher_palavra()
    letras_descobertas = ["_" for letra in palavra]
    tentativas = 6
    letras_erradas = []

    print(Fore.CYAN + "=== Jogo da Forca ===")
    
    while True:
        desenhar_forca(tentativas)
        print("\nPalavra: " + " ".join(letras_descobertas))
        print(Fore.YELLOW + f"Tentativas restantes: {tentativas}")
        print(Fore.MAGENTA + f"Letras erradas: {', '.join(letras_erradas)}")
        
        letra = input(Fore.CYAN + "Digite uma letra: ").lower()
        
        if len(letra) != 1 or not letra.isalpha():
            print(Fore.RED + "Digite apenas uma letra!\n")
            continue
        
        if letra in letras_descobertas or letra in letras_erradas:
            print(Fore.RED + "Você já tentou essa letra!\n")
            continue
        
        if letra in palavra:
            for i, l in enumerate(palavra):
                if l == letra:
                    letras_descobertas[i] = letra
            print(Fore.GREEN + "Boa! Letra correta.\n")
        else:
            tentativas -= 1
            letras_erradas.append(letra)
            print(Fore.RED + "Letra incorreta.\n")
        
        if "_" not in letras_descobertas:
            print(Fore.GREEN + "\nParabéns! Você venceu!")
            print(Fore.CYAN + f"A palavra era: {palavra}\n")
            break
        
        if tentativas == 0:
            desenhar_forca(tentativas)
            print(Fore.RED + "\nVocê perdeu! Fim de jogo.")
            print(Fore.CYAN + f"A palavra era: {palavra}\n")
            break

if __name__ == "__main__":
    jogar_forca()
