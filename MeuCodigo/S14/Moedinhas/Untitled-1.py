def mostrar_menu():
    print("=== BEM-VINDO AO JOGO ===")
    print("1 - Iniciar Jogo")
    print("2 - Instruções")
    print("3 - Créditos")
    print("4 - Sair")


def iniciar_jogo():
    print("Você iniciou o jogo! Boa sorte!")


def mostrar_instrucoes():
    print("Instruções:")
    print("- Escolha opções digitando o número correspondente.")
    print("- Explore, lute e vença!")


def mostrar_creditos():
    print("Créditos:")
    print("Desenvolvido por você com Python 🐍")


def sair():
    print("Saindo do jogo... Até a próxima!")


# Loop principal
while True:
    mostrar_menu()
    escolha = input("Escolha uma opção: ")

    if escolha == "1":
        iniciar_jogo()
    elif escolha == "2":
        mostrar_instrucoes()
    elif escolha == "3":
        mostrar_creditos()
    elif escolha == "4":
        sair()
        break
    else:
        print("Opção inválida. Tente novamente.")
