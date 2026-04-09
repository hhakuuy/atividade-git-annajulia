# Programa que mostra dados de elementos químicos com base na sigla
sigla = input("Digite a sigla do elemento químico (ex: H, O, Na): ")
sigla = sigla.upper() # Garante que a comparação seja feita em maiúsculas

if  sigla == "H":
    print("Elemento: Hidrogênio")
    print("Numéro atômico: 1")
    print("Massa atômica: 1.008 u")
elif sigla == "O":
    print("Elemento: Oxigênio")
    print("Numéro atômico: 8")
    print("Massa atômica: 15.999 u")
elif sigla == "NA":
    print("Elemento: Sódio")
    print("Numéro atômico: 11")
    print("Massa atômica: 22.990 u")
elif sigla == "C":
    print("Elemento: Carbono")
    print("Numéro atômico: 6")
    print("Massa atômica: 12.011 u")
elif sigla == "FE":
    print("Elemento: Ferro")
    print("Numéro atômico: 26")
    print("Massa atômica: 55.845 u")
else:
    print("Elemento não encontrado.")
