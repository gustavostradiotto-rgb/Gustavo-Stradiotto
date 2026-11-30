import hashlib
import string


def cifra_cesar(texto, chave, decodificar=False):
    if decodificar:
        chave = -chave

    resultado = ""

    for letra in texto:
        if letra.isalpha() and letra.isascii():
            base = ord('A') if letra.isupper() else ord('a')
            nova = (ord(letra) - base + chave) % 26 + base
            resultado += chr(nova)
        else:
            resultado += letra

    return resultado


def gerar_hash(texto):
    return hashlib.sha256(texto.encode("utf-8")).hexdigest()


def verificar_hash(texto, hash_original):
    return gerar_hash(texto) == hash_original.strip().lower()


def analisar_senha(senha):
    criterios = [
        len(senha) >= 12,
        any(c.isupper() for c in senha),
        any(c.islower() for c in senha),
        any(c.isdigit() for c in senha),
        any(c in string.punctuation for c in senha)
    ]

    print("\nANÁLISE DA SENHA")
    nomes = [
        "Pelo menos 12 caracteres",
        "Letras maiúsculas",
        "Letras minúsculas",
        "Números",
        "Símbolos"
    ]

    for nome, resultado in zip(nomes, criterios):
        print(f"{nome}: {'OK' if resultado else 'Não atende'}")

    print(f"\nPontuação: {sum(criterios)}/5")


def simulacao_forca_bruta():
    exemplos = [
        "sol123",
        "escola2026",
        "python",
        "senha123",
        "gato2026"
    ]

    hash_alvo = gerar_hash("python")

    print("\nSIMULAÇÃO EDUCATIVA")

    for tentativa, palavra in enumerate(exemplos, 1):
        print(f"Tentativa {tentativa}: verificando exemplo")

        if gerar_hash(palavra) == hash_alvo:
            print("Exemplo encontrado!")
            print("Senhas comuns podem ser descobertas.")
            return

    print("Nenhum exemplo encontrado.")


def menu():
    while True:
        print("\n===== PROTEÇÃO DE INFORMAÇÕES =====")
        print("1 - Codificar mensagem")
        print("2 - Decodificar mensagem")
        print("3 - Gerar hash SHA-256")
        print("4 - Verificar hash")
        print("5 - Analisar senha")
        print("6 - Simular força bruta")
        print("0 - Sair")

        opcao = input("\nEscolha uma opção: ")

        if opcao == "1":
            texto = input("Digite a mensagem: ")
            chave = int(input("Digite o deslocamento: "))
            print("Mensagem:", cifra_cesar(texto, chave))

        elif opcao == "2":
            texto = input("Digite a mensagem codificada: ")
            chave = int(input("Digite o deslocamento: "))
            print("Mensagem:", cifra_cesar(texto, chave, True))

        elif opcao == "3":
            texto = input("Digite o texto: ")
            print("Hash SHA-256:", gerar_hash(texto))

        elif opcao == "4":
            texto = input("Digite o texto original: ")
            hash_original = input("Digite o hash: ")

            if verificar_hash(texto, hash_original):
                print("O hash corresponde ao texto!")
            else:
                print("O hash não corresponde.")

        elif opcao == "5":
            senha = input("Digite uma senha de exemplo: ")
            analisar_senha(senha)

        elif opcao == "6":
            simulacao_forca_bruta()

        elif opcao == "0":
            print("Projeto encerrado!")
            break

        else:
            print("Opção inválida!")


if __name__ == "__main__":
    menu()
