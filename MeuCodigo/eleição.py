# Informações dos candidato
candidato1_numero = 1
candidato1_nome = "João"
candidato1_partido = "Partido A"
candidato1_vice = "Maria"

candidato2_numero = 2
candidato2_nome = "Pedro"
candidato2_partido = "Parido B"
candidato2_vice = "Ana"

candidato3_numero = 3
candidato3_nome = "Ivan"
candidato3_partido ="Partido C"
candidato3_vice = "Joel"

# Solicita ao usuário que digite o número do candidato
numero_candidato = int(input("Digite o número do candidato (1 ou 2):"))

# Verifica o número digitado e exibe as informações
if numero_candidato == candidato1_numero:
    print("Candidato:", candidato1_nome)
    print("Partido:", candidato1_partido)
    print("Vice-prefeito:", candidato1_vice)

elif numero_candidato == candidato2_numero:
    print("Candidato:", candidato2_nome)
    print("Partido:", candidato2_partido)
    print("Vice-prefeito:", candidato2_vice)

elif numero_candidato == candidato3_numero:
    print("Candidato:", candidato3_nome)
    print("Partido:", candidato3_partido)
    print("Vice-prefeito:", candidato3_vice)

else:
    print("Candidato não encontrado.")

