import os

def mostrar():

    if os.path.exists("word.txt"):
        with open("word.txt", "r", encoding="utf-8") as arquivo:
            for i in arquivo:
                print(i.strip())
    else:
        print("\nArquivo não existe")

def escrever():

    with open("word.txt", "a", encoding="utf-8") as arquivo:
        texto = input("\nDigite: ")
        arquivo.write(texto + "\n")

def apagar():

    if os.path.exists("word.txt"):
        os.remove("word.txt")
        print("\nArquivo apagado!")

    else:
        print("\nArquivo não existe!")

def escolha():

    while True:

        print("\nDigite m para mostrar")
        print("Digite e para escrever")
        print("Digite a para apagar")
        print("Digite s para sair")

        dig = input("\nDigite: ").lower()

        if dig == "m":
            mostrar()

        elif dig == "e":
            escrever()

        elif dig == "a":
            apagar()

        elif dig == "s":
            print("\nPrograma encerrado!")
            break

        else:
            print("\nOpção inválida!")

escolha()
