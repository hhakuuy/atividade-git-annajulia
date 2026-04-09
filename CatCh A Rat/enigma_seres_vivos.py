# Enigma 1: Características dos Seres Vivos

# Características a classificar
caracteristicas = [
    "Fazem fotossíntese",
    "Têm células com parede celular",
    "Se alimentam de outros seres vivos",
    "Têm clorofila",
    "Reproduzem-se por esporos",
    "Podem se mover",
    "Crescem em lugares úmidos",
    "Têm folhas, raízes e caules"
]

# Grupos corretos
grupos_corretos = {
    "Plantas": [
        "Fazem fotossíntese",
        "Têm células com parede celular",
        "Têm clorofila",
        "Têm folhas, raízes e caules"
    ],
    "Animais": [
        "Se alimentam de outros seres vivos",
        "Podem se mover"
    ],
    "Fungos": [
        "Reproduzem-se por esporos",
        "Crescem em lugares úmidos"
    ]
}

# Função para classificar características
def classificar_caracteristicas():
    print("Classifique as características nos grupos: Plantas, Animais ou Fungos")
    classificacao = {
        "Plantas": [],
        "Animais": [],
        "Fungos": []
    }

    for caracteristica in caracteristicas:
        grupo = input(f"Qual grupo pertence a característica '{caracteristica}'? (Plantas/Animais/Fungos): ")
        if grupo in classificacao:
            classificacao[grupo].append(caracteristica)
        else:
            print("Grupo inválido! Tente novamente.")

    return classificacao

# Função para verificar respostas
def verificar_respostas(classificacao):
    for grupo, caracteristicas in grupos_corretos.items():
        print(f"\nGrupo: {grupo}")
        print("Características certas:")
        for caracteristica in caracteristicas:
            if caracteristica in classificacao[grupo]:
                print(f" - {caracteristica} (Correto)")
            else:
                print(f" - {caracteristica} (Incorreto)")

# Execução do programa
if __name__ == "__main__":
    classificacao = classificar_caracteristicas()
    verificar_respostas(classificacao)  