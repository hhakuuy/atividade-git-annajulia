# Enigma 2: Fases da Lua

# Fases da Lua na ordem correta
fases_corretas = [
    "Lua Nova",
    "Crescente",
    "Lua Cheia",
    "Minguante"
]

# Função para classificar as fases da Lua
def classificar_fases():
    print("Identifique e ordene as fases da Lua:")
    print("As fases são:")
    for i, fase in enumerate(fases_corretas):
        print(f"{i + 1}. {fase}")

    # Receber a ordem do usuário
    ordem_usuario = []
    for i in range(len(fases_corretas)):
        fase = input(f"Digite a fase da Lua na posição {i + 1}: ")
        ordem_usuario.append(fase.strip())

    return ordem_usuario

# Função para verificar respostas
def verificar_respostas(ordem_usuario):
    print("\nVerificando suas respostas:")
    for i, fase in enumerate(fases_corretas):
        if ordem_usuario[i] == fase:
            print(f"Posição {i + 1}: {fase} (Correto)")
        else:
            print(f"Posição {i + 1}: {fase} (Incorreto, você colocou: {ordem_usuario[i]})")

# Execução do programa
if __name__ == "__main__":
    ordem_usuario = classificar_fases()
    verificar_respostas(ordem_usuario)